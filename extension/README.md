# 迷你世界 UGC3.0 API 助手

写迷你世界 UGC3.0 脚本时的 VS Code 助手，内容来自官方 Wiki <https://dev-wiki.mini1.cn/ugc-wiki/>，版本号就是 Wiki 的抓取日期。

## 功能

**由 Lua 语言服务器提供**（需要安装 Lua 扩展 `sumneko.lua`，本插件会自动完成配置）：

- **自动补全**：输入 `Backpack:` 列出背包模块的全部函数，输入 `TriggerEvent.` 列出全部事件，枚举同理
- **悬停说明**：鼠标停在函数上，显示说明、参数、返回值、官方示例和官方文档链接
- **参数提示**：输入 `(` 后逐个提示参数名、类型和含义
- **组件类型推断**：`self:GetComponent("Move")` 的返回值自动识别为移动组件，后面接着补全它的方法与公开属性。游戏对象上的 `GetComponent` 和 `AddComponent` 同样支持
- **类型检查**：传错参数类型、调用不存在的函数时给出警告

**本插件命令**（`Ctrl+Shift+P` 输入“迷你世界”）：

| 命令 | 快捷键 | 作用 |
|---|---|---|
| 查看光标处 API 的文档 | `Ctrl+Alt+D` | 打开光标所在函数或事件的完整文档，右键菜单里也有 |
| 搜索 API 并插入调用 | `Ctrl+Alt+I` | 按函数名、模块名或中文说明搜索，插入带参数占位的调用 |
| 搜索 API 并查看文档 | | 同上，选中后打开文档 |
| 打开 API 索引 / 事件索引 / Wiki 目录 | | 打开离线文档 |
| 重新把 API 定义挂到 Lua 语言服务器 | | 配置被改乱时用 |

搜索列表里每一项右侧有两个按钮：插入到光标处、在浏览器中打开官方文档。

文档全部打包在插件里，离线可用。

## 收录范围

- 函数库、按对象类型组织的组件接口、组件通用函数、对象函数、全局函数、`Mini.*` 属性类型
- 组件公开属性（类型、读写权限、声明默认值和说明）及组件枚举
- 触发器事件与组件事件，含每个事件回调参数的类型（如 `TriggerEventParam.GameHour`）
- 枚举库里的全部枚举。组件源码的局部枚举仅供文档搜索和查阅

给事件回调参数标注类型后，`event.` 也能补全：

```lua
---@param event TriggerEventParam.PlayerClickBlock
function Script:OnPlayerClickBlock(event)
    print(event.blockid)
end
```

## 设置

| 设置 | 默认 | 说明 |
|---|---|---|
| `miniworldUgc.configureLuaLs` | `true` | 启动时自动把 API 定义加入 `Lua.workspace.library` |
| `miniworldUgc.docOpenMode` | `preview` | 打开文档的方式：`preview` 渲染预览，`source` 只开 Markdown 源文件 |

## 注意

- 🔒 隐藏接口会在搜索列表、悬停说明和离线索引中标注。此类接口的官方页面没有发现公开入口，调用前请自行验证。通过顶部导航或正文链接进入的非侧栏页面也有专门标注。
- Wiki 没有写明组件枚举的实际取值和完整访问方式，补全按文档限定名生成，需在引擎中验证。源码局部枚举不提供全局补全或插入。事件常量使用已有的官方脚本取值记录，尚未核实的常量会在悬停中注明。
- 插件把定义目录写进 VS Code 设置的 `Lua.workspace.library`。如果项目的 `.luarc.json` 自己也设置了 `workspace.library`，会覆盖插件的设置，这时请把插件的 `library` 目录手动加进去（`.luarc.json` 里其他配置项不受影响）。
- 有些接口官方 Wiki 漏记了，比如 `Data.Table`、`TriggerEvent.BlockPlaceBy`，插件里另有一份标注“非官方补充”的定义，依据是官方脚本源码。
- 这是非官方工具。插件代码采用 MIT 许可证；由官方文档生成的类型定义和离线文档，版权归迷你世界官方所有，不在此许可范围内。
