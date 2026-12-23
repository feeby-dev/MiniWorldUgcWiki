# 工具

把 <https://dev-wiki.mini1.cn/ugc-wiki/> 抓下来，转成 `wiki/` 里的文档，再生成 `extension/` 里的插件。以下命令都在仓库根目录执行。

## 常用命令

| 命令 | 作用 | 联网 |
|---|---|---|
| `python tools/update_wiki.py` | 完整更新：抓取、转换、生成索引、打包插件 | 是 |
| `python tools/update_wiki.py --no-crawl` | 用上次下载的 HTML 重新生成（比如改了转换规则） | 否 |
| `python tools/gen_extension.py` | 只重新生成并打包插件，只需要 `wiki/` | 否 |
| `python tools/compare_usage.py <目录>` | 列出一个 Lua 项目调用的官方接口，以及文档里查不到的 | 否 |

**依赖**：Python 3.8 以上。抓取和转换还需要 `beautifulsoup4`（`pip install -r requirements.txt`），打包插件只用标准库。

一次完整抓取以官网页面清单为准，每次请求间隔 0.3 秒。

## 文件

| 文件 | 作用 |
|---|---|
| `update_wiki.py` | 入口，按顺序调用下面四个脚本。先生成到临时目录，全部成功后才替换旧结果 |
| `crawl.py` | 第一步：下载全部页面的 HTML 到 `.cache/download/` |
| `build.py` | 第二步：HTML 转 Markdown，提取函数、事件、组件属性和枚举，识别可见性，生成 `pages/` 和 `wiki_index.json` |
| `gendocs.py` | 第三步：生成 `wiki/` 下的 `README.md`、`ApiIndex.md`、`EventIndex.md` |
| `gen_extension.py` | 第四步：生成插件的类型定义、搜索索引、离线文档，并打包成 `.vsix` |
| `compare_usage.py` | 独立工具，对照一个 Lua 项目与官方文档 |
| `supplements.lua` | 手写的非官方补充定义：Wiki 漏记、但引擎里确实存在的接口。会原样复制进插件 |
| `event_values.json` | 事件常量的真实字符串取值，Wiki 上没有，提取自官方脚本 `componentdef.lua` |

## 哪些文件进版本库

| 内容 | 是否提交 | 说明 |
|---|---|---|
| `wiki/` | 是 | 虽然是生成物，但每次抓取的差异就是官方文档的变化，值得留痕 |
| `tools/`、`extension/` 里的源文件 | 是 | |
| `extension/library*`、`data`、`docs`、`dist` | 否 | 由 `gen_extension.py` 生成，安装包建议发布到 GitHub Releases |
| `.cache/` | 否 | 下载的原始 HTML |

## 原理与已知的坑

- **页面清单**：官网是 VitePress 静态站，首页里内嵌了 `__VP_HASH_MAP__`，列出了站点的全部页面。抓取结果须与清单一致，包含侧栏之外的页面。
- **URL 区分大小写**：清单里的键是全小写的（如 `apis_api.md`），实际地址却是 `apis/API.html`。所以先顺着站内链接爬，链接里的大小写是准的；没有任何链接指向的页面再按键猜，猜不中的登记在 `crawl.py` 的 `KNOWN_PATHS` 里。
- **假 404**：部分不存在的地址不返回 404，而是返回首页。`crawl.py` 会按标题识别出来，不会把首页当成目标页存下。
- **正文范围**：只取页面的 `.vp-doc` 区域，导航、侧栏、页脚都不要。
- **入口可见性**：根据首页侧栏、顶部导航，以及从这些页面经正文链接可达的页面区分 `sidebar`、`navigation`、`linked`、`hidden`。隐藏页面及接口均标注 🔒，实际运行需验证。抓取脚本猜出的 URL 不会将隐藏页判为公开入口。
- **函数识别**：标题后紧跟一个以“参数及类型”开头的列表。**事件识别**：标题后紧跟一个含“事件名”的列表。各接口页顶部的“函数名/函数描述”汇总表用来补充一句话说明。
- **组件识别**：新版每个对象页面按二级标题划分组件，三级标题列方法、公开属性，四级标题列枚举。每页函数、属性数量与官网汇总表核对。相同组件在不同对象页面出现时，索引保留各个来源的页面、锚点及可见性，生成一份组件声明。
- **锚点**：转换时保留 VitePress 标题 ID，以支持同页面内不同组件的同名方法。

## 插件的生成

- **类型定义**：每个函数生成 LuaCATS 注解（`---@param`、`---@return`、说明、官方示例、官网链接），交给 Lua 语言服务器提供补全与悬停。
- **组件属性与枚举**：属性生成字段注解并写明读写权限、文档类型和声明默认值；仅有属性的组件同样提供类型推断。源码局部枚举仅供查阅，其他组件枚举按文档限定名提供补全，实际访问方式及取值需验证。
- **两套定义**：`library-strict/` 照搬 Wiki 的类型；`library/`（默认）把参数一律设为可选、`number` 与 `string` 互通、“是否……”参数接受布尔值。Wiki 标注的类型有不少错误（如界面ID实为字符串却写 `number`），照搬会让正常代码满屏告警，故默认宽松。
- **参数解析**：Wiki 的参数写法不统一，`gen_extension.py` 的 `parse_item`、`expand` 兜住了几种常见格式，文件开头有说明。新出现无法识别的写法时，类型会退化成 `any`，不会出错。
- **打包**：`.vsix` 就是一个特定结构的 zip，`gen_extension.py` 直接用 Python 写出来，所以不需要 Node.js 和 `vsce`。
- **事件取值**：官方新增事件后，用 `python tools/gen_extension.py --componentdef <官方脚本里的 componentdef.lua>` 刷新 `event_values.json`。
- **更新校验**：一键更新会先在临时目录生成文档、索引及插件，检查锚点、组件类型与安装包后再替换旧结果。

## 出问题时

| 现象 | 处理 |
|---|---|
| `crawl.py` 结尾列出“未取到”的页面 | 在浏览器里找到这些页面的实际地址，补进 `crawl.py` 的 `KNOWN_PATHS`，重跑 |
| 函数或事件数量比上次骤减 | 官网可能改了页面结构，对照 `.cache/download/raw/` 里的 HTML 调整 `build.py` 的识别规则，再用 `--no-crawl` 重新生成 |
| 首页取不到 `__VP_HASH_MAP__` | 官网可能换了建站工具，整套方法需要重新评估 |
| 插件的类型定义有注解错误 | 用语言服务器自检：在一个路径里**没有连字符**的目录下执行 `lua-language-server --check=library --checklevel=Information`（可执行文件在 `~/.vscode/extensions/sumneko.lua-*/server/bin/`）。它会把路径中的 `--` 误当成命令行参数 |
