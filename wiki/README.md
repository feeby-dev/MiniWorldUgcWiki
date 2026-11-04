# 迷你世界 UGC3.0 脚本 Wiki 离线汇总

官方开发者文档 <https://dev-wiki.mini1.cn/ugc-wiki/> 的完整离线副本与索引，抓取于 **2026-11-04**。

## 内容

| 文件 | 说明 |
|---|---|
| [ApiIndex.md](ApiIndex.md) | 全部 795 个函数的速查表：模块、说明、参数、返回值，链接到详细页 |
| [EventIndex.md](EventIndex.md) | 全部 243 个事件：事件名、描述、传参 |
| [pages/](pages/) | 官方全部 83 个页面转成的 Markdown，目录结构与官网 URL 一致，站内链接已改成本地相对链接 |
| [wiki_index.json](wiki_index.json) | 机器可读的索引：页面列表、每个函数的参数/返回值/说明/示例代码、每个事件的传参，方便脚本检索 |

每个页面开头都注明了官网原地址。官网是 VitePress 静态站，抓取时以站点内置的页面清单为准，83 个页面全部取到，无遗漏。

## 官方目录（按官网侧栏顺序）

### 快速入门

- [欢迎](pages/index.md)
- [MOD、组件介绍](pages/quickin/ModInstruction.md)
- [什么是Lua编程](pages/quickin/luawh.md)

### 组件介绍

- [组件说明](pages/introduction/cmpIntroduce.md)
- [组件互相操作](pages/introduction/cmpMutualCitations.md)
- [组件通用函数](pages/introduction/componentapi.md)
- [组件属性](pages/introduction/componentattr.md)

### 事件

- [触发器事件管理](pages/apis/triggerevent.md)
- [组件事件管理](pages/apis/componentevent.md)

### 函数库

- [对象模块管理接口 GameObject](pages/apis/gameobject.md)
- [角色模块管理接口 Actor](pages/apis/actor.md)
- [玩家模块管理接口 Player](pages/apis/player.md)
- [生物模块管理接口 Monster](pages/apis/monster.md)
- [方块模块管理接口 Block](pages/apis/block.md)
- [背包模块管理接口 Backpack](pages/apis/backpack.md)
- [界面模块管理接口 CustomUI](pages/apis/customui.md)
- [图文信息模块管理接口 Graphics](pages/apis/graphics.md)
- [区域模块管理接口 Area](pages/apis/area.md)
- [容器模块管理接口 WorldContainer](pages/apis/worldcontainer.md)
- [资源模块管理接口 Mod](pages/apis/mod.md)
- [计时器模块管理接口 Timer](pages/apis/timer.md)
- [状态模块管理接口 Buff](pages/apis/buff.md)
- [消息模块管理接口 Chat](pages/apis/chat.md)
- [普通变量数据管理接口 Data](pages/apis/data.md)
- [数组变量数据管理接口 Array](pages/apis/array.md)
- [二维表变量数据管理接口 Table](pages/apis/table.md)
- [KV表变量数据管理接口 Map](pages/apis/map.md)
- [世界模块管理接口 World](pages/apis/world.md)
- [道具模块管理接口 Item](pages/apis/item.md)
- [剧情动画模块管理接口 Timeline](pages/apis/timeline.md)
- [显示板模块管理接口 DisplayBoard](pages/apis/displayboard.md)
- [全局函数](pages/introduction/globalfunc.md)

### 枚举

- [枚举库](pages/apis/global.md)

### 脚本常见问题

- [开发者常见问题](pages/quickin/questions.md)

### 进阶指南

- [全局函数](pages/introduction/globalfunc.md)
- [触发器脚本交互](pages/introduction/scriptinteraction.md)
- [对象介绍](pages/introduction/obj.md)
- [KV&排行榜介绍](pages/quickin/kvinstruction.md)
- [二维表介绍](pages/introduction/table.md)
- [道具实例](pages/quickin/iteminst.md)

### 显示板

- [模块 Wiki](pages/examples/00_显示板功能Wiki.md)
- [放置你的第一块显示板](pages/examples/01_放置显示板与调整内容.md)
- [制作生物血条](pages/examples/02_制作生物血条_触发器与Lua.md)

### 环境（天空盒）

- [模块 Wiki](pages/data_files/skybox.md)
- [什么是环境](pages/data_files/skybox.md#一、什么是「环境」)
- [环境模板](pages/data_files/skybox.md#二、环境模板-一键套用的预设)
- [可调属性](pages/data_files/skybox.md#三、环境的可调属性-精细调整时用)
- [自定义天空贴图](pages/data_files/skybox.md#四、自定义天空贴图)
- [滤镜](pages/data_files/skybox.md#五、滤镜-画面效果)
- [脚本接口](pages/data_files/skybox.md#六、脚本接口-写-lua-时用)

### 更新日志

- [更新日志](pages/apis/update.md)

## 未列入官方侧栏的页面

以下 39 个页面在站点里存在、可以直接访问，但侧栏没有入口，多数是组件接口与数据表。

**组件接口**：[区域组件接口 Area](pages/cmpapis/area.md)、[背包组件接口 BackpackComponent](pages/cmpapis/backpackcomponent.md)、[基础状态组件接口 BaseState](pages/cmpapis/basestate.md)、[Chest组件接口 Chest](pages/cmpapis/chest.md)、[城市生成组件接口 CityGen](pages/cmpapis/citygen.md)、[特效组件接口 Effect](pages/cmpapis/effect.md)、[模型组件接口 Model](pages/cmpapis/model.md)、[移动组件接口 Move](pages/cmpapis/move.md)、[氧气组件接口 Oxygen](pages/cmpapis/oxygen.md)、[星球基础环境组件接口 PlanetBaseEnvSetting](pages/cmpapis/planetbaseenvsetting.md)、[星球环境组件接口 PlanetEnvironmentSetting](pages/cmpapis/planetenvironmentsetting.md)、[星球规则组件接口 PlanetRule](pages/cmpapis/planetrule.md)、[星球声音组件接口 PlanetSoundSetting](pages/cmpapis/planetsoundsetting.md)、[骑乘组件接口 Ride](pages/cmpapis/ride.md)、[音效组件接口 Sound](pages/cmpapis/sound.md)、[召唤生物方块组件接口 SummonMobBlock](pages/cmpapis/summonmobblock.md)、[标签组件接口 Tag](pages/cmpapis/tag.md)、[变换组件接口 Transform](pages/cmpapis/transform.md)、[显示板组件接口 UIBillboard](pages/cmpapis/uibillboard.md)

**数据表**：[UI动效表数据](pages/data_files/DevUIAnimation.md)、[动作表数据](pages/data_files/DevUIResource.md)、[声音表数据](pages/data_files/Sound.md)、[方块表数据](pages/data_files/blockdef.md)、[状态Buff表数据](pages/data_files/buffdef.md)、[组件总表 —— 迷你世界](pages/data_files/componentwiki.md)、[道具表数据](pages/data_files/itemdef.md)、[生物表数据](pages/data_files/monster.md)、[粒子特效表数据](pages/data_files/particles.md)、[动作表数据](pages/data_files/triggeract.md)

**函数库**：[迷你世界API接口](pages/apis/API.md)、[云服模块管理接口 CloudSever](pages/apis/cloudsever.md)、[no name管理接口 Listen](pages/apis/listen.md)、[Planet管理接口 Planet](pages/apis/planet.md)

**示例**：[实体组件脚本](pages/examples/block.md)、[状态组件脚本](pages/examples/effect.md)、[方块组件脚本](pages/examples/entity.md)、[角色组件脚本](pages/examples/role.md)

**组件介绍**：[迷你世界UGC3.0脚本Wiki](pages/introduction/Scriptmethod.md)

**快速入门**：[组件介绍](pages/quickin/ComponentInstruction.md)

**官网上内容为空的页面**：`pages/introduction/Scriptmethod.md`（官方页面本身没有正文，不是抓取遗漏）

