// 迷你世界 UGC3.0 API 助手
//
// 补全、悬停说明、参数提示、跳转定义都交给 Lua 语言服务器（sumneko.lua）：本插件把
// library/ 里的类型定义挂到它的 Lua.workspace.library 上即可。本插件自己只负责
// “搜索 API”“查看光标处 API 的文档”这类命令和离线文档的打开。
//
// 不依赖任何 npm 包，VS Code 自带的运行环境就能跑。

const vscode = require("vscode");
const fs = require("fs");
const path = require("path");

const LUA_EXTENSION_ID = "sumneko.lua";

let apiItems = null;


function loadApi(context) {
    if (apiItems === null) {
        const file = context.asAbsolutePath(path.join("data", "api.json"));
        apiItems = JSON.parse(fs.readFileSync(file, "utf8")).items;
    }
    return apiItems;
}


// ---------------------------------------------------------------- Lua 语言服务器配置

// 把 library/ 加进 Lua.workspace.library，同时去掉本插件旧版本留下的路径
//
// 插件升级后安装目录会带上新版本号，旧路径若不清掉，语言服务器会同时加载两份定义，
// 补全里每个函数都会出现两次
async function configureLuaLs(context, force) {
    const enabled = vscode.workspace.getConfiguration("miniworldUgc").get("configureLuaLs", true);
    if (!enabled && !force) {
        return;
    }

    if (!vscode.extensions.getExtension(LUA_EXTENSION_ID)) {
        const choice = await vscode.window.showWarningMessage(
            "迷你世界 API 助手的自动补全、悬停说明依赖 Lua 扩展（sumneko.lua），当前未安装。",
            "去安装"
        );
        if (choice === "去安装") {
            vscode.commands.executeCommand("workbench.extensions.search", LUA_EXTENSION_ID);
        }
        return;
    }

    const strict = vscode.workspace.getConfiguration("miniworldUgc").get("typeCheck", "loose") === "strict";
    const libPath = context.asAbsolutePath(strict ? "library-strict" : "library");
    const config = vscode.workspace.getConfiguration("Lua");
    const hasWorkspace = (vscode.workspace.workspaceFolders || []).length > 0;
    const target = hasWorkspace ? vscode.ConfigurationTarget.Workspace : vscode.ConfigurationTarget.Global;

    const inspected = config.inspect("workspace.library") || {};
    const current = (hasWorkspace ? inspected.workspaceValue : inspected.globalValue) || [];

    // 旧版语言服务器里这一项是对象 { 路径: true }，新版是数组，两种都兼容
    const isObject = !Array.isArray(current) && typeof current === "object";
    const entries = isObject ? Object.keys(current).filter((k) => current[k]) : current.slice();

    const norm = (p) => path.normalize(p).toLowerCase();
    const isOurs = (p) => /miniworld-ugc-wiki[^\\/]*[\\/]library(-strict)?[\\/]?$/i.test(p);
    const kept = entries.filter((p) => !isOurs(p) || norm(p) === norm(libPath));

    if (kept.some((p) => norm(p) === norm(libPath)) && kept.length === entries.length) {
        return;     // 已经配好，无需改动
    }

    if (!kept.some((p) => norm(p) === norm(libPath))) {
        kept.push(libPath);
    }

    const value = isObject ? Object.fromEntries(kept.map((p) => [p, true])) : kept;
    await config.update("workspace.library", value, target);

    vscode.window.showInformationMessage(
        "迷你世界 API 定义已挂到 Lua 语言服务器" + (hasWorkspace ? "（写入了工作区设置）" : "（写入了用户设置）") + "，补全与悬停说明稍后生效。"
    );
}


// ---------------------------------------------------------------- 打开文档

function findHeadingLine(file, item) {
    const lines = fs.readFileSync(file, "utf8").split(/\r?\n/);
    const anchor = (item.anchor || "").toLowerCase();
    // 新版页面中多个组件可能有同名方法，使用保留的 VitePress 锚点精确定位。
    for (let i = 0; i < lines.length; i++) {
        const match = /^<a id="([^"]+)"><\/a>$/.exec(lines[i]);
        if (match && match[1].toLowerCase() === anchor) {
            return i + 1;
        }
    }
    const name = item.label.split(/[:.]/).pop();
    for (let i = 0; i < lines.length; i++) {
        const m = /^#{1,6}\s+(.*)$/.exec(lines[i]);
        if (!m) {
            continue;
        }
        const text = m[1].trim();
        if (text.toLowerCase() === anchor || text === name || text.startsWith(name + " ")) {
            return i;
        }
    }
    return 0;
}


async function openDoc(context, relPath, item) {
    const file = context.asAbsolutePath(path.join("docs", relPath));
    const uri = vscode.Uri.file(file);
    const line = item ? findHeadingLine(file, item) : 0;
    const mode = vscode.workspace.getConfiguration("miniworldUgc").get("docOpenMode", "preview");

    if (mode === "source") {
        const doc = await vscode.workspace.openTextDocument(uri);
        const editor = await vscode.window.showTextDocument(doc, { preview: true, viewColumn: vscode.ViewColumn.Beside });
        const pos = new vscode.Position(line, 0);
        editor.selection = new vscode.Selection(pos, pos);
        editor.revealRange(new vscode.Range(pos, pos), vscode.TextEditorRevealType.AtTop);
        return;
    }

    // 预览模式：先在后台打开源文件并滚到目标行，再打开预览。预览会跟随源文件的滚动位置
    const doc = await vscode.workspace.openTextDocument(uri);
    const editor = await vscode.window.showTextDocument(doc, { preview: true, viewColumn: vscode.ViewColumn.Beside, preserveFocus: false });
    const pos = new vscode.Position(line, 0);
    editor.selection = new vscode.Selection(pos, pos);
    editor.revealRange(new vscode.Range(pos, pos), vscode.TextEditorRevealType.AtTop);
    await vscode.commands.executeCommand("markdown.showPreview", uri);
}


// ---------------------------------------------------------------- 搜索与插入

function toPickItem(item) {
    const icons = { event: "$(symbol-event)", function: "$(symbol-method)", property: "$(symbol-property)", enum: "$(symbol-enum-member)" };
    const icon = item.visibility === "hidden" ? "$(lock)" : icons[item.kind] || "$(symbol-method)";
    const visibility = { hidden: "隐藏接口，调用需验证", linked: "非侧栏 · 正文链接可达", navigation: "非侧栏 · 顶部导航可达", unknown: "官网入口状态未核实" };
    const description = [visibility[item.visibility], item.editorHidden ? "编辑器面板隐藏，使用需验证" : "", item.desc].filter(Boolean).join(" · ");
    const buttons = [];
    if (item.insertable !== false) {
        buttons.push({ iconPath: new vscode.ThemeIcon("insert"), tooltip: "插入到光标处" });
    }
    buttons.push({ iconPath: new vscode.ThemeIcon("link-external"), tooltip: "在浏览器中打开官方文档" });
    return {
        label: `${icon} ${item.label}`,
        description,
        detail: item.params && item.params.length ? item.params.join("，") : undefined,
        item: item,
        buttons,
    };
}


function insertCall(item) {
    if (item.insertable === false) {
        vscode.window.showWarningMessage("此枚举在组件源码的局部作用域，仅供查阅。");
        return;
    }
    const editor = vscode.window.activeTextEditor;
    if (!editor) {
        vscode.window.showWarningMessage("没有可插入的编辑器");
        return;
    }
    let snippet;
    if (item.kind !== "function") {
        snippet = item.insert;
    } else {
        const args = (item.paramNames || []).map((p, i) => "${" + (i + 1) + ":" + p + "}").join(", ");
        snippet = (item.callPrefix || "") + item.insert + "(" + args + ")$0";
    }
    editor.insertSnippet(new vscode.SnippetString(snippet));
}


function pickApi(context, initialValue, onAccept) {
    const qp = vscode.window.createQuickPick();
    qp.placeholder = "输入函数名、模块名或中文说明，例如 AddItem、背包、玩家进入";
    qp.matchOnDescription = true;
    qp.matchOnDetail = true;
    qp.items = loadApi(context).map(toPickItem);
    if (initialValue) {
        qp.value = initialValue;
    }
    qp.onDidTriggerItemButton((e) => {
        qp.hide();
        if (e.button.tooltip.startsWith("插入")) {
            insertCall(e.item.item);
        } else {
            vscode.env.openExternal(vscode.Uri.parse(e.item.item.url));
        }
    });
    qp.onDidAccept(() => {
        const sel = qp.selectedItems[0];
        qp.hide();
        if (sel) {
            onAccept(sel.item);
        }
    });
    qp.onDidHide(() => qp.dispose());
    qp.show();
}


// 光标处的单词：优先取 Module:Func / Module.Func，取不到就取单个标识符
function wordAtCursor() {
    const editor = vscode.window.activeTextEditor;
    if (!editor) {
        return "";
    }
    const doc = editor.document;
    const range = doc.getWordRangeAtPosition(editor.selection.active, /[A-Za-z_][A-Za-z0-9_]*(?:[:.][A-Za-z_][A-Za-z0-9_]*)*/);
    return range ? doc.getText(range) : "";
}


async function lookupWord(context) {
    const word = wordAtCursor();
    const items = loadApi(context);
    if (word) {
        const last = word.split(/[:.]/).pop();
        // 完全匹配 Module:Func 或事件全名时直接打开；只有函数名时看是否唯一
        const exact = items.filter((it) => it.label === word || it.label === word.replace(".", ":"));
        const byName = items.filter((it) => it.label.split(/[:.]/).pop() === last);
        const hit = exact.length === 1 ? exact[0] : (byName.length === 1 ? byName[0] : null);
        if (hit) {
            await openDoc(context, hit.doc, hit);
            return;
        }
        pickApi(context, last, (it) => openDoc(context, it.doc, it));
        return;
    }
    pickApi(context, "", (it) => openDoc(context, it.doc, it));
}


// ---------------------------------------------------------------- 入口

function activate(context) {
    const reg = (id, fn) => context.subscriptions.push(vscode.commands.registerCommand(id, fn));

    reg("miniworldUgc.searchApi", () => pickApi(context, "", (it) => openDoc(context, it.doc, it)));
    reg("miniworldUgc.insertApi", () => pickApi(context, "", insertCall));
    reg("miniworldUgc.lookupWord", () => lookupWord(context));
    reg("miniworldUgc.openApiIndex", () => openDoc(context, "ApiIndex.md"));
    reg("miniworldUgc.openEventIndex", () => openDoc(context, "EventIndex.md"));
    reg("miniworldUgc.openDocsHome", () => openDoc(context, "WIKI_README.md"));
    reg("miniworldUgc.configureLuaLs", () => configureLuaLs(context, true));

    configureLuaLs(context, false).catch((e) => console.error("[迷你世界API助手]", e));

    // 切换严格/宽松模式时换挂对应的定义目录
    context.subscriptions.push(vscode.workspace.onDidChangeConfiguration((e) => {
        if (e.affectsConfiguration("miniworldUgc.typeCheck") || e.affectsConfiguration("miniworldUgc.configureLuaLs")) {
            configureLuaLs(context, false).catch((err) => console.error("[迷你世界API助手]", err));
        }
    }));
}


function deactivate() {}


module.exports = { activate, deactivate };
