# 迷你世界 UGC3.0 脚本 API 索引

共 **793** 个函数、**34** 个对象组件、**243** 个组件属性、**22** 组组件枚举（重复组件按标识合并）。

可见性按官网抓取时的导航和正文链接判断。🔒 隐藏表示未发现公开入口，调用前请自行验证；非侧栏页面若能从公开页面链接进入，会注明入口类型。所有接口的实际运行行为仍以引擎为准。

全局模块用冒号调用，如 `Backpack:AddItem(...)`；组件需先取得实例，如 `self:GetComponent("Move"):Jump()`。同一组件适用的对象类型见各组来源。

## 模块目录

| 模块 | 来源 | 可见性 | 函数 | 属性 | 枚举 |
|---|---|---|---|---|---|
| [Component](#cmp-component) | [组件函数](pages/introduction/componentapi.md#getgameobject)（侧栏） | 侧栏 | 31 | 1 | 0 |
| [componentattr](#introduction-componentattr-componentattr) | [组件属性](pages/introduction/componentattr.md#mini-number)（侧栏） | 侧栏 | 13 | 0 | 0 |
| [GameObject](#apis-gameobject-gameobject) | [对象模块管理接口 GameObject](pages/apis/gameobject.md#findobject)（侧栏） | 侧栏 | 7 | 0 | 0 |
| [Actor](#apis-actor-actor) | [角色模块管理接口 Actor](pages/apis/actor.md#getitemid)（侧栏） | 侧栏 | 75 | 0 | 0 |
| [Player](#apis-player-player) | [玩家模块管理接口 Player](pages/apis/player.md#gethostuin)（侧栏） | 侧栏 | 75 | 0 | 0 |
| [Monster](#apis-monster-monster) | [生物模块管理接口 Monster](pages/apis/monster.md#getactorid)（侧栏） | 侧栏 | 14 | 0 | 0 |
| [Block](#apis-block-block) | [方块模块管理接口 Block](pages/apis/block.md#issolidblock)（侧栏） | 侧栏 | 28 | 0 | 0 |
| [Backpack](#apis-backpack-backpack) | [背包模块管理接口 Backpack](pages/apis/backpack.md#setgriditem)（侧栏） | 侧栏 | 40 | 0 | 0 |
| [CustomUI](#apis-customui-customui) | [界面模块管理接口 CustomUI](pages/apis/customui.md#settext)（侧栏） | 侧栏 | 58 | 0 | 0 |
| [Graphics](#apis-graphics-graphics) | [图文信息模块管理接口 Graphics](pages/apis/graphics.md#makegraphicstext)（侧栏） | 侧栏 | 40 | 0 | 0 |
| [Area](#apis-area-area) | [区域模块管理接口 Area](pages/apis/area.md#createareaprefab)（侧栏） | 侧栏 | 29 | 0 | 0 |
| [WorldContainer](#apis-worldcontainer-worldcontainer) | [容器模块管理接口 WorldContainer](pages/apis/worldcontainer.md#checkstorage)（侧栏） | 侧栏 | 16 | 0 | 0 |
| [Mod](#apis-mod-mod) | [资源模块管理接口 Mod](pages/apis/mod.md#getcfgidbyassetid)（侧栏） | 侧栏 | 1 | 0 | 0 |
| [Timer](#apis-timer-timer) | [计时器模块管理接口 Timer](pages/apis/timer.md#isexist)（侧栏） | 侧栏 | 12 | 0 | 0 |
| [Buff](#apis-buff-buff) | [状态模块管理接口 Buff](pages/apis/buff.md#addbuff)（侧栏） | 侧栏 | 12 | 0 | 0 |
| [Chat](#apis-chat-chat) | [消息模块管理接口 Chat](pages/apis/chat.md#sendsystemmsg)（侧栏） | 侧栏 | 1 | 0 | 0 |
| [Data](#apis-data-data) | [普通变量数据管理接口 Data](pages/apis/data.md#setvalue)（侧栏） | 侧栏 | 3 | 0 | 0 |
| [Array](#apis-array-array) | [数组变量数据管理接口 Array](pages/apis/array.md#setvalue)（侧栏） | 侧栏 | 20 | 0 | 0 |
| [Table](#apis-table-table) | [二维表变量数据管理接口 Table](pages/apis/table.md#updateallvalue)（侧栏） | 侧栏 | 15 | 0 | 0 |
| [Map](#apis-map-map) | [一维表变量数据管理接口 Map](pages/apis/map.md#setvalueandcallback)（侧栏） | 侧栏 | 16 | 0 | 0 |
| [World](#apis-world-world) | [世界模块管理接口 World](pages/apis/world.md#stopparticleonpos)（侧栏） | 侧栏 | 73 | 0 | 0 |
| [Item](#apis-item-item) | [道具模块管理接口 Item](pages/apis/item.md#getitemname)（侧栏） | 侧栏 | 33 | 0 | 0 |
| [Timeline](#apis-timeline-timeline) | [剧情动画模块管理接口 Timeline](pages/apis/timeline.md#playforall)（侧栏） | 侧栏 | 7 | 0 | 0 |
| [DisplayBoard](#apis-displayboard-displayboard) | [显示板模块管理接口 DisplayBoard](pages/apis/displayboard.md#settext)（侧栏） | 侧栏 | 19 | 0 | 0 |
| [Chest](#cmp-chest) | [方块对象组件接口](pages/cmpapis/block.md#component-chest)（侧栏） | 侧栏 | 10 | 0 | 0 |
| [Model](#cmp-model) | [方块对象组件接口](pages/cmpapis/block.md#component-model)（侧栏）、[实体对象组件接口](pages/cmpapis/entity.md#component-model)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-model)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-model)（侧栏） | 侧栏 | 45 | 2 | 0 |
| [SummonMobBlock](#cmp-summonmobblock) | [方块对象组件接口](pages/cmpapis/block.md#component-summonmobblock)（侧栏） | 侧栏 | 1 | 4 | 0 |
| [Tag](#cmp-tag) | [方块对象组件接口](pages/cmpapis/block.md#component-tag)（侧栏）、[实体对象组件接口](pages/cmpapis/entity.md#component-tag)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-tag)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-tag)（侧栏） | 侧栏 | 5 | 0 | 0 |
| [Area](#cmp-area) | [实体对象组件接口](pages/cmpapis/entity.md#component-area)（侧栏） | 侧栏 | 1 | 1 | 0 |
| [Effect](#cmp-effect) | [实体对象组件接口](pages/cmpapis/entity.md#component-effect)（侧栏） | 侧栏 | 7 | 2 | 0 |
| [Physics](#cmp-physics) | [实体对象组件接口](pages/cmpapis/entity.md#component-physics)（侧栏） | 侧栏 | 0 | 6 | 0 |
| [Rebound](#cmp-rebound) | [实体对象组件接口](pages/cmpapis/entity.md#component-rebound)（侧栏） | 侧栏 | 0 | 1 | 0 |
| [Sound](#cmp-sound) | [实体对象组件接口](pages/cmpapis/entity.md#component-sound)（侧栏） | 侧栏 | 1 | 5 | 1 |
| [Transform](#cmp-transform) | [实体对象组件接口](pages/cmpapis/entity.md#component-transform)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-transform)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-transform)（侧栏） | 侧栏 | 16 | 3 | 0 |
| [UIBillboard](#cmp-uibillboard) | [实体对象组件接口](pages/cmpapis/entity.md#component-uibillboard)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-uibillboard)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-uibillboard)（侧栏） | 侧栏 | 13 | 10 | 0 |
| [CityGen](#cmp-citygen) | [世界对象组件接口](pages/cmpapis/world.md#component-citygen)（侧栏） | 侧栏 | 1 | 1 | 0 |
| [WorldRuleBackPackPlatformTab](#cmp-worldrulebackpackplatformtab) | [世界对象组件接口](pages/cmpapis/world.md#component-worldrulebackpackplatformtab)（侧栏） | 侧栏 | 0 | 3 | 0 |
| [WorldRuleBaseSetting](#cmp-worldrulebasesetting) | [世界对象组件接口](pages/cmpapis/world.md#component-worldrulebasesetting)（侧栏） | 侧栏 | 0 | 7 | 1 |
| [WorldRuleCameraSetting](#cmp-worldrulecamerasetting) | [世界对象组件接口](pages/cmpapis/world.md#component-worldrulecamerasetting)（侧栏） | 侧栏 | 0 | 3 | 0 |
| [WorldRuleCloudSetting](#cmp-worldrulecloudsetting) | [世界对象组件接口](pages/cmpapis/world.md#component-worldrulecloudsetting)（侧栏） | 侧栏 | 0 | 3 | 1 |
| [WorldRulePhysicalSetting](#cmp-worldrulephysicalsetting) | [世界对象组件接口](pages/cmpapis/world.md#component-worldrulephysicalsetting)（侧栏） | 侧栏 | 0 | 1 | 0 |
| [WorldRuleSkybox](#cmp-worldruleskybox) | [世界对象组件接口](pages/cmpapis/world.md#component-worldruleskybox)（侧栏） | 侧栏 | 0 | 2 | 0 |
| [WorldRuleSound](#cmp-worldrulesound) | [世界对象组件接口](pages/cmpapis/world.md#component-worldrulesound)（侧栏） | 侧栏 | 0 | 9 | 2 |
| [WorldRuleSpecialSetting](#cmp-worldrulespecialsetting) | [世界对象组件接口](pages/cmpapis/world.md#component-worldrulespecialsetting)（侧栏） | 侧栏 | 0 | 6 | 0 |
| [PlanetBaseEnvSetting](#cmp-planetbaseenvsetting) | [星球组件接口](pages/cmpapis/planet.md#component-planetbaseenvsetting)（侧栏） | 侧栏 | 4 | 9 | 1 |
| [PlanetEnvironmentSetting](#cmp-planetenvironmentsetting) | [星球组件接口](pages/cmpapis/planet.md#component-planetenvironmentsetting)（侧栏） | 侧栏 | 6 | 9 | 0 |
| [PlanetRule](#cmp-planetrule) | [星球组件接口](pages/cmpapis/planet.md#component-planetrule)（侧栏） | 侧栏 | 2 | 1 | 0 |
| [PlanetSoundSetting](#cmp-planetsoundsetting) | [星球组件接口](pages/cmpapis/planet.md#component-planetsoundsetting)（侧栏） | 侧栏 | 2 | 1 | 0 |
| [BaseState](#cmp-basestate) | [生物对象组件接口](pages/cmpapis/mob.md#component-basestate)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-basestate)（侧栏） | 侧栏 | 4 | 17 | 0 |
| [Collider](#cmp-collider) | [生物对象组件接口](pages/cmpapis/mob.md#component-collider)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-collider)（侧栏） | 侧栏 | 0 | 10 | 3 |
| [DropItem](#cmp-dropitem) | [生物对象组件接口](pages/cmpapis/mob.md#component-dropitem)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-dropitem)（侧栏） | 侧栏 | 0 | 36 | 5 |
| [Fight](#cmp-fight) | [生物对象组件接口](pages/cmpapis/mob.md#component-fight)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-fight)（侧栏） | 侧栏 | 0 | 15 | 2 |
| [HP](#cmp-hp) | [生物对象组件接口](pages/cmpapis/mob.md#component-hp)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-hp)（侧栏） | 侧栏 | 0 | 3 | 0 |
| [Move](#cmp-move) | [生物对象组件接口](pages/cmpapis/mob.md#component-move)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-move)（侧栏） | 侧栏 | 9 | 17 | 0 |
| [Ride](#cmp-ride) | [生物对象组件接口](pages/cmpapis/mob.md#component-ride)（侧栏） | 侧栏 | 4 | 28 | 4 |
| [BackpackComponent](#cmp-backpackcomponent) | [角色对象组件接口](pages/cmpapis/player.md#component-backpackcomponent)（侧栏） | 侧栏 | 1 | 13 | 1 |
| [PlayerController](#cmp-playercontroller) | [角色对象组件接口](pages/cmpapis/player.md#component-playercontroller)（侧栏） | 侧栏 | 0 | 0 | 0 |
| [SurviveComponent](#cmp-survivecomponent) | [角色对象组件接口](pages/cmpapis/player.md#component-survivecomponent)（侧栏） | 侧栏 | 0 | 14 | 1 |
| [globalfunc](#introduction-globalfunc-globalfunc) | [全局函数](pages/introduction/globalfunc.md#json-decode)（侧栏） | 侧栏 | 8 | 0 | 0 |
| [obj](#introduction-obj-obj) | [对象介绍](pages/introduction/obj.md#getid)（侧栏） | 侧栏 | 7 | 0 | 0 |
| [CloudSever](#apis-cloudsever-cloudsever) | [云服模块管理接口 CloudSever](pages/apis/cloudsever.md#setdatalistbykey)（正文链接（非侧栏）） | 正文链接（非侧栏） | 3 | 0 | 0 |
| [Listen](#apis-listen-listen) | [no name管理接口 Listen](pages/apis/listen.md#addgraphicslistenparam)（🔒 隐藏，调用需验证） | 🔒 隐藏，调用需验证 | 1 | 0 | 0 |
| [Planet](#apis-planet-planet) | [Planet管理接口 Planet](pages/apis/planet.md#releasepreloadedplanet)（🔒 隐藏，调用需验证） | 🔒 隐藏，调用需验证 | 4 | 0 | 0 |

<a id="cmp-component"></a>

## Component — 组件函数

来源：[组件函数](pages/introduction/componentapi.md#getgameobject)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [GetGameObject](pages/introduction/componentapi.md#getgameobject) | 侧栏 | 获取该组件挂载的对象实例 | 无 | ret:GameObject 挂载对象 |
| [GetGameObjectId](pages/introduction/componentapi.md#getgameobjectid) | 侧栏 | 获取组件挂载的对象实例id | 无 | ret:GameObject 挂载对象 |
| [IsValid](pages/introduction/componentapi.md#isvalid) | 侧栏 | 获取组件是否有效 | 无 | ret: boolean 是否有效 |
| [AddComponent](pages/introduction/componentapi.md#addcomponent) | 侧栏 | 在组件所在的对象上添加指定组件 | string 组件id | ret:component 组件对象 |
| [RemoveComponent](pages/introduction/componentapi.md#removecomponent) | 侧栏 | 删除在组件所在的对象上的指定组件 | string 组件id | ret: 无 |
| [GetComponent](pages/introduction/componentapi.md#getcomponent) | 侧栏 | 获取组件所在对象上的指定组件 | string 组件id | ret:component 组件对象 |
| [PushCustomEvent](pages/introduction/componentapi.md#pushcustomevent) | 侧栏 | 发送自定义消息(异步) | string 消息id<br>多个基本数据类型 消息内容 | ret: 无 |
| [PushCustomEventSync](pages/introduction/componentapi.md#pushcustomeventsync) | 侧栏 | 发送自定义消息(同步) | string 消息id<br>多个基本数据类型 消息内容 | ret: 无 |
| [AddCustomEvent](pages/introduction/componentapi.md#addcustomevent) | 侧栏 | 监听自定义消息（广播） | string 消息id<br>function 回调函数 | ret: 无 |
| [RemoveCustomEvent](pages/introduction/componentapi.md#removecustomevent) | 侧栏 | 移除自定义事件监听 | string 消息id | ret: 无 |
| [AddTriggerEvent](pages/introduction/componentapi.md#addtriggerevent) | 侧栏 | 添加触发事件 | string 事件类型<br>function 回调函数<br>number\|string 过滤参数1(可不传) 使用请参考 触发器事件参数过滤<br>number\|string 过滤参数2(可不传) | ret: 无 |
| [RemoveTriggerEvent](pages/introduction/componentapi.md#removetriggerevent) | 侧栏 | 移除触发事件监听 | string 事件类型 | ret: 无 |
| [PushEvent](pages/introduction/componentapi.md#pushevent) | 侧栏 | 发送对象事件(异步) | string 自定义事件类型<br>多个基本数据类型 事件内容 | ret: 无 |
| [PushEventSync](pages/introduction/componentapi.md#pusheventsync) | 侧栏 | 发送对象事件(同步) | string 自定义事件类型<br>多个基本数据类型 消息内容 | ret: 无 |
| [AddEvent](pages/introduction/componentapi.md#addevent) | 侧栏 | 监听对象事件 | string 事件类型<br>function 回调函数<br>number 事件触发的优先级（可不传）<br>number\|string 事件过滤参数1（可不传）<br>number\|string 事件过滤参数2（可不传） | ret: 无 |
| [RemoveEvent](pages/introduction/componentapi.md#removeevent) | 侧栏 | 移除对象的事件监听 | string 事件类型 | ret: 无 |
| [DoTaskInTime](pages/introduction/componentapi.md#dotaskintime) | 侧栏 | 启动定时器在指定时间执行任务 | function 回调函数<br>number 时间间隔（秒） | ret: 无 |
| [DoPeriodicTask](pages/introduction/componentapi.md#doperiodictask) | 侧栏 | 启动定时器周期性执行任务 | function 回调函数<br>number 间隔时间（秒）<br>number 延迟开始第一次执行时间（默认0）<br>number 执行次数（默认无限次） | ret: 无 |
| [ClearAllTask](pages/introduction/componentapi.md#clearalltask) | 侧栏 | 清除所有定时器任务 | 无 | ret: 无 |
| [SetEventIsEnable](pages/introduction/componentapi.md#seteventisenable) | 侧栏 | 设置是否启用事件 | function 事件回调函数<br>boolean 是否启用 | ret: 无 |
| [ThreadWork](pages/introduction/componentapi.md#threadwork) | 侧栏 | 启动新协程 | function 协程执行函数 | ret: 无 |
| [ThreadWait](pages/introduction/componentapi.md#threadwait) | 侧栏 | 线程等待 | number 等待时间（默认一帧） | ret: 无 |
| [PushCloudServerMsg](pages/introduction/componentapi.md#pushcloudservermsg) | 侧栏 | 该方法的主要作用：发送云服广播消息(异步)， 只有同个对象上监听的组件才能收到事件 | string 自定义事件类型<br>多个基本数据类型 事件内容 | ret: 无 |
| [AddCloudSeverEvent](pages/introduction/componentapi.md#addcloudseverevent) | 侧栏 | 该方法的主要作用：接收云服事件 可以监听的事件列表参考 组件事件管理 | string 事件类型<br>function 回调函数 | ret: 无 |
| [RemoveCloudSeverEvent](pages/introduction/componentapi.md#removecloudseverevent) | 侧栏 | 该方法的主要作用：移除云服消息监听 | string 消息id | ret: 无 |
| [GetName](pages/cmpapis/block.md#component-common) | 侧栏 | 返回组件标识。 | — | — |
| [IsEnable](pages/cmpapis/block.md#component-common) | 侧栏 | 返回组件是否启用。 | — | — |
| [IsEventEnable](pages/cmpapis/block.md#component-common) | 侧栏 | 查询指定回调是否允许执行；未提供回调时返回nil。 | fn: any | — |
| [IsEnableByPos](pages/cmpapis/block.md#component-common) | 侧栏 | 读取方块坐标处该组件的启用数据；不支持方块数据时返回false。 | x: any<br>y: any<br>z: any | — |
| [SetEnableByPos](pages/cmpapis/block.md#component-common) | 侧栏 | 写入方块坐标处该组件的启用数据；无返回值。 | x: any<br>y: any<br>z: any<br>flag: any | — |
| [__IsDevComponent](pages/cmpapis/block.md#component-common) | 侧栏 | 返回是否为开发者组件。 | — | — |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [transform](pages/cmpapis/block.md#component-common) | 侧栏 | Component | 只读 | 未声明 | 只读的变换组件引用，未提供时为nil。 |

<a id="introduction-componentattr-componentattr"></a>

## componentattr — 组件属性

来源：[组件属性](pages/introduction/componentattr.md#mini-number)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [Mini.Number](pages/introduction/componentattr.md#mini-number) | 侧栏 |  | number: number 数值 | — |
| [Mini.String](pages/introduction/componentattr.md#mini-string) | 侧栏 |  | string: string 字符串 | — |
| [Mini.Bool](pages/introduction/componentattr.md#mini-bool) | 侧栏 |  | bool: boolean 布尔值 | — |
| [Mini.Color](pages/introduction/componentattr.md#mini-color) | 侧栏 |  | color: number,string 16进制颜色值或字符串 | — |
| [Mini.Vec3](pages/introduction/componentattr.md#mini-vec3) | 侧栏 |  | vec3: table 三维坐标xyz | — |
| [Mini.MobType](pages/introduction/componentattr.md#mini-mobtype) | 侧栏 |  | mobtype: number,string 官方生物类型id或prefab预制id | — |
| [Mini.Block](pages/introduction/componentattr.md#mini-block) | 侧栏 |  | block: number,string 官方方块类型id或prefab预制id | — |
| [Mini.Item](pages/introduction/componentattr.md#mini-item) | 侧栏 |  | item: number,string 官方道具类型id或prefab预制id | — |
| [Mini.Effect](pages/introduction/componentattr.md#mini-effect) | 侧栏 |  | effect: number 官方特效类型id | — |
| [Mini.Picture](pages/introduction/componentattr.md#mini-picture) | 侧栏 |  | picture: string 图片id | — |
| [Mini.Buff](pages/introduction/componentattr.md#mini-buff) | 侧栏 |  | buff: number string 官方状态类型id或prefab预制id | — |
| [Mini.Sound](pages/introduction/componentattr.md#mini-sound) | 侧栏 |  | sound:number string 官方音效类型id或prefab预制id | — |
| [Mini.Model](pages/introduction/componentattr.md#mini-model) | 侧栏 |  | model: string 模型id | — |

<a id="apis-gameobject-gameobject"></a>

## GameObject — 对象模块管理接口 GameObject

来源：[对象模块管理接口 GameObject](pages/apis/gameobject.md#findobject)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [FindObject](pages/apis/gameobject.md#findobject) | 侧栏 | 根据ID查找游戏对象 | id: number / string 游戏对象唯一标识 | obj:object游戏对象；未找到返回nil |
| [FindUIObject](pages/apis/gameobject.md#finduiobject) | 侧栏 | 获取UI对象 | id: number / string UI对象唯一标识 | obj:objectUI游戏对象；未找到返回nil |
| [FindBlockObject](pages/apis/gameobject.md#findblockobject) | 侧栏 | 查找方块类别对象 | id: number / string 方块类型ID | obj:object方块类别对象；未找到返回nil |
| [CreatePrefabInst](pages/apis/gameobject.md#createprefabinst) | 侧栏 | 使用预制ID创建对象 | prefabId: string 预制体ID<br>worldId: number 星球ID(可选)<br>x: number X坐标<br>y: number Y坐标<br>z: number Z坐标<br>trigger: boolean 是否触发事件(可选) | obj:object创建的游戏对象；失败返回nil |
| [CreatePrefab](pages/apis/gameobject.md#createprefab) | 侧栏 | 创建对象列表 | objectType: number 对象类型(ObjType) ObjType<br>prefabId: number / string 类型ID或预制ID<br>x: number X坐标<br>y: number Y坐标<br>z: number Z坐标<br>num: number 数量(可选)<br>trigger: boolean 是否触发事件(可选)<br>worldId: number 星球ID(可选) | objids: table 创建对象列表(安全对象)；失败返回nil |
| [Destroy](pages/apis/gameobject.md#destroy) | 侧栏 | 删除对象 | objId: number / string 对象ID | bool: boolean 是否删除成功 |
| [GetObjectPrefab](pages/apis/gameobject.md#getobjectprefab) | 侧栏 | 获取对象预制ID | objId: number 对象ID | id: number / string 预制ID<br>num: number 对象类型(多返回值)；失败返回nil |

<a id="apis-actor-actor"></a>

## Actor — 角色模块管理接口 Actor

来源：[角色模块管理接口 Actor](pages/apis/actor.md#getitemid)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [GetItemId](pages/apis/actor.md#getitemid) | 侧栏 | 获取掉落物类型ID | objid: number 掉落物对象ID | id: number 掉落物类型ID(失败返回nil) |
| [GetDropItemNum](pages/apis/actor.md#getdropitemnum) | 侧栏 | 获取掉落物品数量 | objid: number 掉落物对象ID | num: number 掉落物品数量 |
| [SetTeam](pages/apis/actor.md#setteam) | 侧栏 | 设置角色队伍 | objid: number 角色对象ID<br>teamid: number 队伍ID(AbsoluteCampType) AbsoluteCampType<br>bResetAttr: boolean 是否重置属性(仅玩家有效，默认false) | bool: boolean 是否设置成功 |
| [GetTeam](pages/apis/actor.md#getteam) | 侧栏 | 获取角色队伍 | objid: number 角色对象ID | id: number 队伍ID(失败返回nil) |
| [AddHp](pages/apis/actor.md#addhp) | 侧栏 | 增加角色当前生命值 | objid: number 角色对象ID<br>hp: number 血量值(hp>0增加血量,hp<0减少血量) | bool: boolean 是否操作成功 |
| [GetMaxHP](pages/apis/actor.md#getmaxhp) | 侧栏 | 获取最大生命值 | objid: number 角色对象ID | num: number 最大生命值(失败返回nil) |
| [ShowNickName](pages/apis/actor.md#shownickname) | 侧栏 | 设置昵称显示 | objid: number 角色对象ID<br>bshow: boolean 是否显示昵称 | bool: boolean 是否设置成功 |
| [SetNickName](pages/apis/actor.md#setnickname) | 侧栏 | 设置角色昵称 | objid: number 角色对象ID<br>nickname: string 昵称 | bool: boolean 是否设置成功 |
| [GetNickName](pages/apis/actor.md#getnickname) | 侧栏 | 获取角色昵称 | objid: number 角色对象ID | name: string 角色昵称(失败返回nil) |
| [GetObjWorldId](pages/apis/actor.md#getobjworldid) | 侧栏 | 获取角色所在星球ID | objid: number 角色对象ID | id: number 星球ID(失败返回-1) |
| [IsPlayer](pages/apis/actor.md#isplayer) | 侧栏 | 检查对象是否为玩家 | objid: number 对象ID | bool: boolean 是否为玩家 |
| [PlaySoundEffectById](pages/apis/actor.md#playsoundeffectbyid) | 侧栏 | 播放音效 | objid: number 角色对象ID<br>soundId: number 声音ID<br>volume: number 音量(0-100，实际会转换为0-1)<br>pitch: number 音调(默认1.0)<br>isLoop: boolean 是否循环播放(默认false) | bool: boolean 是否播放成功 |
| [StopSoundEffectById](pages/apis/actor.md#stopsoundeffectbyid) | 侧栏 | 停止音效 | objid: number 角色对象ID<br>soundId: number 声音ID | bool: boolean 是否停止成功 |
| [PauseSoundEffectById](pages/apis/actor.md#pausesoundeffectbyid) | 侧栏 | 暂停/恢复音效 | objid: number 角色对象ID<br>soundId: number 声音ID(-1表示暂停所有音效)<br>pause: boolean true暂停/false恢复 | bool: boolean 是否操作成功 |
| [RotateFaceToActor](pages/apis/actor.md#rotatefacetoactor) | 侧栏 | 生物朝向目标 | objid: number 生物对象ID<br>targetid: number 目标生物对象ID | bool: boolean 是否旋转成功 |
| [GetMotion](pages/apis/actor.md#getmotion) | 侧栏 | 获取对象移动速度 | objid: number 对象ID | x: number 运动速度X<br>y: number 运动速度Y<br>z: number 运动速度Z(未移动时速度为0) |
| [SetBeHurtTarget](pages/apis/actor.md#setbehurttarget) | 侧栏 | 设置仇恨目标 | objid: number 生物对象ID<br>targetid: number 目标生物对象ID | bool: boolean 是否设置成功 |
| [GetActorFacade](pages/apis/actor.md#getactorfacade) | 侧栏 | 获取角色外观 | objid: number 对象ID<br>bhasequip: boolean 是否包含装备(默认false，仅玩家有效) | facade: string 对象外观描述信息(失败返回nil) |
| [CompareMainModel](pages/apis/actor.md#comparemainmodel) | 侧栏 | 比较主模型外观 | facade1: string 外观类型1<br>facade2: string 外观类型2 | bool: boolean 是否相等(参数错误返回false) |
| [PlayBodyParticleById](pages/apis/actor.md#playbodyparticlebyid) | 侧栏 | 播放粒子特效 | objid: number 生物对象ID<br>particleId: number / string / table 粒子特效ID或ID数组<br>ptme: number 时长(单位：秒)<br>offset: table 偏移(默认{x=0,y=0,z=0})<br>rot: table 旋转(默认{x=0,y=0,z=0})<br>scale: table 缩放(默认{x=1,y=1,z=1}) | bool: boolean 是否播放成功 |
| [StopBodyEffectById](pages/apis/actor.md#stopbodyeffectbyid) | 侧栏 | 停止粒子特效 | objid: number 生物对象ID<br>particleId: number / string / table 粒子特效ID或ID数组 | bool: boolean 是否停止成功 |
| [SetBodyParticleTransform](pages/apis/actor.md#setbodyparticletransform) | 侧栏 | 设置粒子特效变换 | objid: number 生物对象ID<br>particleId: number / string / table 粒子特效ID或ID数组<br>offset: table 偏移(默认{x=0,y=0,z=0})<br>rot: table 旋转(默认{x=0,y=0,z=0})<br>scale: table 缩放(默认{x=1,y=1,z=1}) | bool: boolean 是否设置成功 |
| [Jump](pages/apis/actor.md#jump) | 侧栏 | 对象跳跃 | objid: number 对象ID | bool: boolean 是否跳跃成功 |
| [GetRidingActorObjId](pages/apis/actor.md#getridingactorobjid) | 侧栏 | 获取骑乘生物ID | objid: number 角色对象ID | id: number 生物对象ID(失败返回0) |
| [GetFaceDirection](pages/apis/actor.md#getfacedirection) | 侧栏 | 获取对象朝向 | objid: number 对象ID | pos: table 轴向上的方向向量{x=number,y=number,z=number}(失败返回nil) |
| [TryMoveToActor](pages/apis/actor.md#trymovetoactor) | 侧栏 | 对象移动到目标 | objid: number 执行动作的对象ID<br>targetObjid: number 目标对象ID<br>speed: number 移动速度 | bool: boolean 是否移动成功 |
| [SetFaceDirection](pages/apis/actor.md#setfacedirection) | 侧栏 | 设置对象朝向 | objid: number 对象ID<br>x: number 轴向方向X<br>y: number 轴向方向Y<br>z: number 轴向方向Z | bool: boolean 是否设置成功 |
| [KillSelf](pages/apis/actor.md#killself) | 侧栏 | 击败对象 | objid: number 生物对象ID | bool: boolean 是否击败成功 |
| [SetAttr](pages/apis/actor.md#setattr) | 侧栏 | 设置角色属性 | objid: number 角色对象ID<br>atttype: number 属性类型枚举(RoleAttr) RoleAttr<br>val: number 属性值 | bool: boolean 是否设置成功 |
| [IncreasesAttr](pages/apis/actor.md#increasesattr) | 侧栏 | 增加角色属性值 | objid: number 角色对象ID<br>atttype: number 属性类型枚举(RoleAttr) RoleAttr<br>val: number 增加值 | bool: boolean 是否增加成功 |
| [GetAttr](pages/apis/actor.md#getattr) | 侧栏 | 获取角色属性值 | objid: number 角色对象ID<br>atttype: number 属性类型枚举(RoleAttr) RoleAttr | num: number 属性值(失败返回nil) |
| [SetActorPermissions](pages/apis/actor.md#setactorpermissions) | 侧栏 | 设置对象权限 | objid: number 对象ID<br>ability: number 行为枚举(Ability) Ability<br>switch: boolean 是否开启 | bool: boolean 是否设置成功 |
| [GetActorPermissions](pages/apis/actor.md#getactorpermissions) | 侧栏 | 获取对象权限 | objid: number 对象ID<br>ability: number 行为枚举(Ability) Ability | bool: boolean 权限开关状态 |
| [SetFaceYaw](pages/apis/actor.md#setfaceyaw) | 侧栏 | 设置面向角度 | objid: number 生物对象ID<br>yaw: number 面朝角度 | bool: boolean 是否设置成功 |
| [GetFaceYaw](pages/apis/actor.md#getfaceyaw) | 侧栏 | 获取面向角度 | objid: number 生物对象ID | num: number 面朝角度(失败返回nil) |
| [SetFacePitch](pages/apis/actor.md#setfacepitch) | 侧栏 | 设置仰望角度 | objid: number 生物对象ID<br>pitch: number 仰望角度 | bool: boolean 是否设置成功 |
| [GetFacePitch](pages/apis/actor.md#getfacepitch) | 侧栏 | 获取仰望角度 | objid: number 生物对象ID | num: number 仰望角度(失败返回nil) |
| [SetPosition](pages/apis/actor.md#setposition) | 侧栏 | 设置角色位置 | objid: number 角色对象ID<br>x: number 目标X坐标<br>y: number 目标Y坐标<br>z: number 目标Z坐标 | bool: boolean 是否设置成功 |
| [GetPosition](pages/apis/actor.md#getposition) | 侧栏 | 获取对象位置 | objid: number 对象ID | x: number 目标X坐标<br>y: number 目标Y坐标<br>z: number 目标Z坐标(失败返回nil) |
| [ChangeCustomModel](pages/apis/actor.md#changecustommodel) | 侧栏 | 改变对象外观 | objid: number 对象ID<br>modleName: string 对象外观描述 | bool: boolean 是否改变成功 |
| [RecoverinitialModel](pages/apis/actor.md#recoverinitialmodel) | 侧栏 | 恢复对象外观 | objid: number 对象ID | bool: boolean 是否恢复成功 |
| [ActorHurt](pages/apis/actor.md#actorhurt) | 侧栏 | 对象造成伤害 | objid: number 攻击者对象ID<br>targetid: number 目标对象ID<br>damage: number 伤害值<br>attacktype: number 伤害类型枚举(HurtType) HurtType<br>ignoreResist: boolean 忽略伤害抵抗<br>ignoreTriggerEvent: boolean 忽略触发伤害事件 | bool: boolean 是否造成伤害成功 |
| [SetImmuneType](pages/apis/actor.md#setimmunetype) | 侧栏 | 设置免疫伤害类型 | objid: number 对象ID<br>immunetype: number 伤害类型枚举(HurtType，-1表示免疫所有伤害) HurtType<br>isadd: boolean 是否开启免疫 | bool: boolean 是否设置成功 |
| [ChangActorMoveType](pages/apis/actor.md#changactormovetype) | 侧栏 | 改变移动方式 | objid: number 对象ID<br>moveMode: number 移动模式枚举(MoveType) MoveType | bool: boolean 是否改变成功(角色没有对应能力时返回失败) |
| [GetActorMovementMode](pages/apis/actor.md#getactormovementmode) | 侧栏 | 获取移动模式 | objid: number 对象ID | num: number 移动模式枚举(MoveType)(失败返回nil) |
| [GetBoundSzie](pages/apis/actor.md#getboundszie) | 侧栏 | 获取模型大小 | objid: number 角色对象ID | vec: table 模型大小{x=长,y=高,z=宽}(失败返回nil) |
| [RandomFacadeID](pages/apis/actor.md#randomfacadeid) | 侧栏 | 随机外观ID | 无 | id: string 随机外观ID(失败返回nil) |
| [GetObjType](pages/apis/actor.md#getobjtype) | 侧栏 | 获取对象类型 | objid: number 对象ID | itype: number 对象类型枚举(ObjType)(失败返回nil) |
| [TryMoveToPos](pages/apis/actor.md#trymovetopos) | 侧栏 | 移动对象到位置（寻路） | objid: number 角色对象ID<br>x: number 目标X坐标<br>y: number 目标Y坐标<br>z: number 目标Z坐标<br>cancontrol: boolean 是否能控制(默认true)<br>bshowtip: boolean 是否显示提示(默认false) | bool: boolean 是否移动成功 |
| [AppendSpeed](pages/apis/actor.md#appendspeed) | 侧栏 | 附加速度 | objid: number 对象ID<br>vx: number 轴向速度X<br>vy: number 轴向速度Y<br>vz: number 轴向速度Z | bool: boolean 是否附加成功 |
| [FindNearestBlock](pages/apis/actor.md#findnearestblock) | 侧栏 | 查找最近方块 | objid: number 对象ID<br>blockid: number / string 查找的方块类型ID<br>blockRange: number 查找范围(传1表示1格方块距离) | x: number 方块坐标X<br>y: number 方块坐标Y<br>z: number 方块坐标Z(失败返回nil) |
| [GetEyeHeight](pages/apis/actor.md#geteyeheight) | 侧栏 | 获取角色眼睛高度 | objid: number 角色对象ID | num: number 眼睛高度(失败返回nil) |
| [ClearActorWithId](pages/apis/actor.md#clearactorwithid) | 侧栏 | 清除指定类型生物 | actorid: number / string 生物类型ID<br>bkill: boolean 是否杀死生物(默认false，影响是否产生掉落物)<br>worldId: number 星球ID(默认当前主机所在星球) | bool: boolean 是否清除成功 |
| [IsExist](pages/apis/actor.md#isexist) | 侧栏 | 对象是否存在 | objid: number 对象ID | bool: boolean 是否存在 |
| [PlayAnim](pages/apis/actor.md#playanim) | 侧栏 | 对象播放动作 | objid: number 对象ID<br>animid: number / string 动作ID<br>speed: number 播放速度<br>loop: number / boolean 播放模式(AnimMode)或是否循环 AnimMode | bool: boolean 是否播放成功 |
| [PlayHandAnim](pages/apis/actor.md#playhandanim) | 侧栏 | 对象手持播放动作 | objid: number 对象ID<br>animid: number / string 动作ID<br>speed: number 播放速度<br>loop: number / boolean 播放模式(AnimMode)或是否循环 AnimMode | bool: boolean 是否播放成功 |
| [MountActor](pages/apis/actor.md#mountactor) | 侧栏 | 角色骑乘 | objid: number 对象ID<br>rideobjid: number 被骑乘对象ID<br>isContrl: boolean 是否控制<br>isCloseAI: boolean 是否关闭AI | bool: boolean 是否骑乘成功 |
| [DisMountActor](pages/apis/actor.md#dismountactor) | 侧栏 | 角色取消骑乘 | objid: number 对象ID | bool: boolean 是否取消成功 |
| [PickupActor](pages/apis/actor.md#pickupactor) | 侧栏 | 角色举起角色 | objidA:number:对象objidA,objidB:number:对象objidB | bool: boolean 是否举起成功 |
| [TryPickupActorForward](pages/apis/actor.md#trypickupactorforward) | 侧栏 | 尝试抓取前方对象 | objid: number 角色对象ID<br>distance: number 抓取距离 | bool: boolean 是否抓取成功 |
| [DropActor](pages/apis/actor.md#dropactor) | 侧栏 | 尝试投掷角色 | objid: number 投掷动作对象ID<br>dir: table 投掷方向{x=number,y=number,z=number}<br>isThrow: boolean 是否投掷<br>speed: number 投掷速度<br>hasInertance: boolean 是否有惯性 | bool: boolean 是否投掷成功 |
| [EscapePickup](pages/apis/actor.md#escapepickup) | 侧栏 | 尝试逃脱抓举 | objid: number 被抓举的对象ID | bool: boolean 是否逃脱成功 |
| [SetBtreeVarValue](pages/apis/actor.md#setbtreevarvalue) | 侧栏 | 设置行为树变量 | objid: number 生物对象ID<br>varid: string 变量ID<br>val:any变量值 | bool: boolean 是否设置成功(组数据无法设置) |
| [GetBtreeVarValue](pages/apis/actor.md#getbtreevarvalue) | 侧栏 | 获取行为树变量 | objid: number 生物对象ID<br>varid: string 变量ID | val:any变量值(失败返回nil，组数据无法获取) |
| [GetDropItemInstanceId](pages/apis/actor.md#getdropiteminstanceid) | 侧栏 | 获取掉落物实例ID | objid: number 掉落物对象ID | id: string 道具实例ID(失败返回nil) |
| [SetAblePick](pages/apis/actor.md#setablepick) | 侧栏 | 设置掉落物可拾取 | objid: number 掉落物对象ID<br>able: boolean 是否可以拾取 | bool: boolean 是否设置成功 |
| [GetEntityFacade](pages/apis/actor.md#getentityfacade) | 侧栏 | 获取实体类型外观 | prefab: string 实体类型名称 | facade: string 外观描述信息(失败返回nil) |
| [PickupItem](pages/apis/actor.md#pickupitem) | 侧栏 | 角色拾取物品 | objid: number 角色对象ID<br>itemobjid: number 掉落物或投掷物对象ID<br>bforcepickup: boolean 是否强制拾取(默认false) | num: number 拾取数量(失败返回0) |
| [GetPickupObjID](pages/apis/actor.md#getpickupobjid) | 侧栏 | 获取举起行为中的角色ID | objid: number 角色对象ID<br>roleType: number 角色类型(1=举起者CARRYING, 2=被举起者CARRIED) | id: number 角色对象ID(失败返回0) |
| [HasTags](pages/apis/actor.md#hastags) | 侧栏 | 对象是否有标签 | objid: number 对象ID<br>tags: string / table 标签或标签数组<br>mathcmode: number 匹配方式(MatchMode) MatchMode<br>bexactmatch: boolean 每条标签是否精确匹配 | bool: boolean 是否具有标签 |
| [GetTags](pages/apis/actor.md#gettags) | 侧栏 | 获取对象标签列表 | objid: number 对象ID | tags: table 标签数组(失败返回nil) |
| [AddTags](pages/apis/actor.md#addtags) | 侧栏 | 添加标签 | objid: number 对象ID<br>tags: string / table 标签或标签数组(数值字母下划线组合)<br>icount: number 引用计数(默认1) | bool: boolean 是否添加成功 |
| [RemoveTags](pages/apis/actor.md#removetags) | 侧栏 | 删除标签 | objid: number 对象ID<br>tags: string / table 标签或标签数组<br>icount: number 引用计数(默认0，传0全部删除) | bool: boolean 是否删除成功 |
| [ClearTags](pages/apis/actor.md#cleartags) | 侧栏 | 清空所有标签 | objid: number 对象ID | bool: boolean 是否清空成功 |
| [PlayAnimByObj](pages/apis/actor.md#playanimbyobj) | 侧栏 | 对象播放对象动作 | objidA: number 对象ID A<br>objidB: number 对象ID B<br>breplay: boolean 是否重新播放(默认false) | bool: boolean 是否播放成功(仅玩家、生物、实体生效) |

<a id="apis-player-player"></a>

## Player — 玩家模块管理接口 Player

来源：[玩家模块管理接口 Player](pages/apis/player.md#gethostuin)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [GetHostUin](pages/apis/player.md#gethostuin) | 侧栏 | 获取房主Uin | 无 | ret: number / nil 玩家Uin |
| [SetGameResults](pages/apis/player.md#setgameresults) | 侧栏 | 设置对局结果 | objid: number 玩家Uin<br>result: number 游戏结果（TeamResults） TeamResults | ret: boolean 是否成功 |
| [SetGameWin](pages/apis/player.md#setgamewin) | 侧栏 | 设置玩家胜利 | objid: number 玩家Uin | ret: boolean 是否成功 |
| [GetCurToolID](pages/apis/player.md#getcurtoolid) | 侧栏 | 获取手持道具ID | objid: number 玩家Uin | ret: number / string / nil 道具ID |
| [GetShotcutIndex](pages/apis/player.md#getshotcutindex) | 侧栏 | 获取当前快捷栏索引（索引从1开始） | objid: number 玩家Uin | ret: number / nil 索引值 |
| [SetShotcutIndex](pages/apis/player.md#setshotcutindex) | 侧栏 | 设置当前快捷栏索引 | objid: number 玩家Uin<br>index: number 快捷栏索引（1~8） | ret: boolean 是否成功 |
| [SetSkillCD](pages/apis/player.md#setskillcd) | 侧栏 | 设置技能CD | objid: number 玩家Uin<br>itemid: number / string 道具类型或资源id<br>cd: number 冷却时间 | ret: boolean 是否成功 |
| [ReviveToPos](pages/apis/player.md#revivetopos) | 侧栏 | 玩家在指定位置复活 | objid: number 玩家Uin<br>x: number / table 方块坐标x或坐标表{x=方块坐标x,y=方块坐标y,z=方块坐标z,worldId=星球ID}<br>y: number / nil 方块坐标y<br>z: number / nil 方块坐标z<br>worldId: number / nil 星球ID | ret: boolean 是否成功 |
| [SetRevivePoint](pages/apis/player.md#setrevivepoint) | 侧栏 | 设置玩家复活点 | objid: number 玩家Uin<br>x: number / table 方块坐标x或坐标表{x=方块坐标x,y=方块坐标y,z=方块坐标z,worldId=星球ID}<br>y: number / nil 方块坐标y<br>z: number / nil 方块坐标z<br>worldId: number / nil 星球ID | ret: boolean 是否成功 |
| [NotifyGameInfo2Self](pages/apis/player.md#notifygameinfo2self) | 侧栏 | 显示飘窗文字 | objid: number 玩家Uin<br>info: string 文本内容 | ret: boolean 是否成功 |
| [KickPlayer](pages/apis/player.md#kickplayer) | 侧栏 | 移除玩家 | objid: number 玩家Uin | ret: boolean 是否成功 |
| [RotateCamera](pages/apis/player.md#rotatecamera) | 侧栏 | 旋转摄像机角度 | objid: number 玩家Uin<br>yaw: number 视角偏航角<br>pitch: number 视角俯仰角 | ret: boolean 是否成功 |
| [ShakeCamera](pages/apis/player.md#shakecamera) | 侧栏 | 抖动镜头 | objid: number 玩家Uin<br>duration: number 持续时间<br>power: number 强度（1~1000） | ret: boolean 是否成功 |
| [StopShakeCamera](pages/apis/player.md#stopshakecamera) | 侧栏 | 停止抖动镜头 | objid: number 玩家Uin | ret: boolean 是否成功 |
| [RotateCameraToActor](pages/apis/player.md#rotatecameratoactor) | 侧栏 | 旋转摄像机朝向目标 | objid: number 玩家Uin<br>targetid: number 目标对象objid | ret: boolean 是否成功 |
| [ChangeViewMode](pages/apis/player.md#changeviewmode) | 侧栏 | 切换视角模式 | objid: number 玩家Uin<br>viewmode: number 视角枚举(ViewPortType) ViewPortType<br>islock:bool是否锁定 | ret: boolean 是否成功 |
| [IsEquipByResID](pages/apis/player.md#isequipbyresid) | 侧栏 | 是否装备指定装备 | objid: number 玩家Uin<br>itemid: number / string 道具类型或资源id | ret: boolean 是否已装备 |
| [IsHandWeaponSpellEnhancementActive](pages/apis/player.md#ishandweaponspellenhancementactive) | 侧栏 | 手持武器铭刻法术强化方向激活状态 | uin: number 玩家Uin<br>enhanceIndex: number 强化方向索引(1-8) | ret: boolean 是否激活 |
| [GetAimPos](pages/apis/player.md#getaimpos) | 侧栏 | 获取准心位置 | objid: number 玩家Uin | x: number / nil 坐标x<br>y: number / nil 坐标y<br>z: number / nil 坐标z |
| [GetAimDir](pages/apis/player.md#getaimdir) | 侧栏 | 获取准心方向 | objid: number 玩家Uin | dir: table / nil 单位方向向量{x=单位方向x,y=单位方向y,z=单位方向z} |
| [GetRayOriginPos](pages/apis/player.md#getrayoriginpos) | 侧栏 | 获取射线起点位置 | objid: number 玩家Uin | x: number / nil 坐标x<br>y: number / nil 坐标y<br>z: number / nil 坐标z |
| [PlayMusic](pages/apis/player.md#playmusic) | 侧栏 | 播放背景音乐2D | objid: number 玩家Uin<br>musicId: string 声音ID<br>volume: number 音量<br>pitch: number 音调<br>isLoop:bool是否循环 | ret: boolean 是否成功 |
| [StopMusic](pages/apis/player.md#stopmusic) | 侧栏 | 停止背景音乐2D | objid: number 玩家Uin<br>musicId: string 声音ID | ret: boolean 是否成功 |
| [PauseMusic](pages/apis/player.md#pausemusic) | 侧栏 | 暂停/恢复背景音乐 | objid: number 玩家Uin<br>musicId: string 声音ID<br>pause:booltrue暂停/false恢复 | ret: boolean 是否成功 |
| [OpenUIView](pages/apis/player.md#openuiview) | 侧栏 | 打开UI界面 | objid: number 玩家Uin<br>uiname: number 自定义UIID<br>effectid: number / nil 动作ID(可缺省)<br>time: number / nil 动画时间(可缺省) | ret: boolean 是否成功 |
| [HideUIView](pages/apis/player.md#hideuiview) | 侧栏 | 隐藏UI界面 | objid: number 玩家Uin<br>uiname: number 自定义UIID<br>effectid: number / nil 动作ID(可缺省)<br>time: number / nil 动画时间(可缺省) | ret: boolean 是否成功 |
| [GetClientInfo](pages/apis/player.md#getclientinfo) | 侧栏 | 获取客机类型 | uin: number / nil 玩家Uin（兼容参数，当前未使用） | ret: number 设备类型（DeviceType：1 PC 2 Android 3 iOS） |
| [GetNickname](pages/apis/player.md#getnickname) | 侧栏 | 获取玩家昵称 | objid: number 玩家Uin | name: string / nil 玩家昵称 |
| [OpenDevGoodsBuyDialog](pages/apis/player.md#opendevgoodsbuydialog) | 侧栏 | 打开开发者商品购买弹框 | objid: number 玩家Uin<br>devGoodsId: number 商品ID<br>customDesc: string 自定义商品描述 | ret: boolean 是否成功 |
| [OpenDevGoodsBuyDetailedDialog](pages/apis/player.md#opendevgoodsbuydetaileddialog) | 侧栏 | 打开开发者商品详情页 | objid: number 玩家Uin<br>devGoodsId: number 商品ID | ret: boolean 是否成功 |
| [OpenDevStore](pages/apis/player.md#opendevstore) | 侧栏 | 打开开发者商店 | objid: number 玩家Uin | ret: boolean 是否成功 |
| [OpenDevStoreTab](pages/apis/player.md#opendevstoretab) | 侧栏 | 打开开发者商店二级分类 | objid: number 玩家Uin<br>page: string 分类页码<br>name: string 分类名称 | ret: boolean 是否成功 |
| [OpenDevGoodsPage](pages/apis/player.md#opendevgoodspage) | 侧栏 | 打开开发者商店一级页面 | playerid: number 玩家Uin<br>pagetype: number 页面枚举值(MiniShopPage) MiniShopPage<br>pagetitle: string 页面标题 | ret: boolean 是否成功 |
| [GetMiniCurrency](pages/apis/player.md#getminicurrency) | 侧栏 | 获取迷你币数量 | objid: number 玩家Uin<br>itype: number 币种类型(MiniCurrency) MiniCurrency | num: number 数量 |
| [GetPlayerCostStatic](pages/apis/player.md#getplayercoststatic) | 侧栏 | 获取玩家消费统计 | playerid: number 玩家Uin<br>tbegin: number 开始时间<br>tend: number 结束时间<br>costtype: number 查询类型（MiniCurrency） MiniCurrency | icount: number 消费数量（-1表示失败） |
| [StandReportEvent](pages/apis/player.md#standreportevent) | 侧栏 | 上报埋点事件 | playerid: number 玩家Uin<br>eventstr: string 事件名称 | ret: boolean 是否成功 |
| [ClearMotion](pages/apis/player.md#clearmotion) | 侧栏 | 清空运动趋势 | uin: number 玩家Uin | ret: boolean 是否成功 |
| [SetMobileVibrate](pages/apis/player.md#setmobilevibrate) | 侧栏 | 手机震动 | playerid: number 玩家Uin<br>time: number 震动时长(ms)<br>amplitude: number 震动强度(1~255) | ret: boolean 是否成功 |
| [GetScreenSpacePos](pages/apis/player.md#getscreenspacepos) | 侧栏 | 获取屏幕坐标 | playerid: number 玩家Uin<br>x: number 坐标x(cm)<br>y: number 坐标y(cm)<br>z: number 坐标z(cm) | retX:number:x坐标 retY:number:y坐标 |
| [GetScreenSpacePosV2](pages/apis/player.md#getscreenspaceposv2) | 侧栏 | 获取屏幕坐标V2 | playerid: number 玩家Uin<br>x: number 方块坐标x<br>y: number 方块坐标y<br>z: number 方块坐标z | retX:number:x坐标 retY:number:y坐标 |
| [SendFriendApply](pages/apis/player.md#sendfriendapply) | 侧栏 | 发送好友申请 | playerid: number 玩家Uin<br>uin2: number 目标玩家Uin | ret: boolean 是否成功 |
| [SetCameraPosTransformTo](pages/apis/player.md#setcamerapostransformto) | 侧栏 | 摄像机移动到位置 | playerid: number 玩家Uin<br>vec: table 位置坐标（单位：方块）<br>animid: number 缓动枚举(Easing) Easing<br>time: number 动画时长 | ret: boolean 是否成功 |
| [SetCameraRotTransformTo](pages/apis/player.md#setcamerarottransformto) | 侧栏 | 摄像机旋转到角度 | playerid: number 玩家Uin<br>vec: table 角度坐标<br>animid: number 缓动枚举(Easing) Easing<br>time: number 动画时长 | ret: boolean 是否成功 |
| [SetCameraFovTransformTo](pages/apis/player.md#setcamerafovtransformto) | 侧栏 | 摄像机FOV到值 | playerid: number 玩家Uin<br>fov: number FOV值<br>animid: number 缓动枚举(Easing) Easing<br>time: number 动画时长 | ret: boolean 是否成功 |
| [SetCameraPosTransformBy](pages/apis/player.md#setcamerapostransformby) | 侧栏 | 摄像机按偏移移动 | playerid: number 玩家Uin<br>vec: table 相对当前位置的偏移量<br>animid: number 缓动枚举(Easing) Easing<br>time: number 动画时长 | ret: boolean 是否成功 |
| [SetCameraRotTransformBy](pages/apis/player.md#setcamerarottransformby) | 侧栏 | 摄像机相对旋转 | playerid: number 玩家Uin<br>vec: table 相对角度<br>animid: number 缓动枚举(Easing) Easing<br>time: number 动画时长 | ret: boolean 是否成功 |
| [SetCameraFovTransformBy](pages/apis/player.md#setcamerafovtransformby) | 侧栏 | 摄像机按偏移调整视野 | playerid: number 玩家Uin<br>fov: number 相对当前FOV的增减量（非目标FOV）<br>animid: number 缓动枚举(Easing) Easing<br>time: number 动画时长 | ret: boolean 是否成功 |
| [SetCameraAttrState](pages/apis/player.md#setcameraattrstate) | 侧栏 | 设置摄像机属性开关 | playerid: number 玩家Uin<br>attr: number 摄像机属性(CameraModel) CameraModel<br>enable:bool是否启用 | ret: boolean 是否成功 |
| [SetCameraRotMode](pages/apis/player.md#setcamerarotmode) | 侧栏 | 设置摄像机旋转模式 | playerid: number 玩家Uin<br>attr: number 摄像机旋转模式(CameraRotate) CameraRotate | ret: boolean 是否成功 |
| [SetCameraMountObj](pages/apis/player.md#setcameramountobj) | 侧栏 | 摄像机挂载对象 | playerid: number 玩家Uin<br>objid: number 挂载对象ID | ret: boolean 是否成功 |
| [SetCameraMountPos](pages/apis/player.md#setcameramountpos) | 侧栏 | 摄像机挂载位置 | playerid: number 玩家Uin<br>pos: table 挂载位置坐标 | ret: boolean 是否成功 |
| [ResetCameraAttr](pages/apis/player.md#resetcameraattr) | 侧栏 | 重置摄像机 | playerid: number 玩家Uin | ret: boolean 是否成功 |
| [OpenBoxByPos](pages/apis/player.md#openboxbypos) | 侧栏 | 打开箱子 | objid: number 玩家Uin<br>x: number / table 方块x坐标或坐标table<br>y: number / nil 方块y坐标<br>z: number / nil 方块z坐标 | ret: boolean 是否成功 |
| [GetFirstInviter](pages/apis/player.md#getfirstinviter) | 侧栏 | 获取首次邀请人 | objid: number 被邀请玩家Uin | uin: number / nil 邀请人玩家Uin（失败时回调错误码number） |
| [HasFriend](pages/apis/player.md#hasfriend) | 侧栏 | 是否好友 | playerid: number 玩家Uin<br>friendid: number 目标玩家Uin | ret: boolean 是否成功上报 |
| [GetMiniVipLevel](pages/apis/player.md#getminiviplevel) | 侧栏 | 获取VIP等级 | playerid: number 玩家Uin | ret: boolean 是否成功上报 |
| [ChangPlayerMoveType](pages/apis/player.md#changplayermovetype) | 侧栏 | 切换移动方式 | uin: number 玩家Uin<br>moveType: number 移动方式枚举(MoveType) MoveType | ret: boolean 是否成功 |
| [GunGetMagazine](pages/apis/player.md#gungetmagazine) | 侧栏 | 获取弹匣子弹数 | uin: number 玩家Uin | ret: number 子弹数 |
| [PlayAdvertising](pages/apis/player.md#playadvertising) | 侧栏 | 播放广告 | objid: number 玩家Uin<br>adname: string 广告名称 | code: number 执行结果(ErrorCode) ErrorCode<br>objid: number 玩家Uin<br>adname: string 广告名称 |
| [OpenInnerView](pages/apis/player.md#openinnerview) | 侧栏 | 打开/关闭游戏内弹窗 | uin: number 玩家Uin<br>iview: number 弹窗类型枚举(InnerPopUpview) InnerPopUpview<br>bopen:bool是否打开<br>data:any / nil 弹窗附加数据（如储物箱需传入位置） | ret: boolean 是否成功 |
| [SetItemAttAction](pages/apis/player.md#setitemattaction) | 侧栏 | 设置道具能力开关 | objid: number 玩家Uin<br>itemid: number / string 道具ID或资源ID<br>atttype: number 能力枚举(ItemAbility) ItemAbility<br>switch:bool是否开启 | ret: boolean 是否成功 |
| [ForceOpenBoxUI](pages/apis/player.md#forceopenboxui) | 侧栏 | 强制打开箱子UI | objid: number 玩家Uin<br>itemid: number 枚举(WorkStage) Stage | ret: boolean 是否成功 |
| [ItemSkillCDEnter](pages/apis/player.md#itemskillcdenter) | 侧栏 | 道具技能进入冷却 | objid: number 玩家Uin<br>itemid: number / string 道具ID或资源ID<br>cd: number / nil 冷却时长 | ret: boolean 是否成功 |
| [ItemSkillCDDone](pages/apis/player.md#itemskillcddone) | 侧栏 | 道具技能结束冷却 | objid: number 玩家Uin<br>itemid: number / string 道具ID或资源ID | ret: boolean 是否成功 |
| [SetGunActionState](pages/apis/player.md#setgunactionstate) | 侧栏 | 设置枪械动作开关 | objid: number 玩家Uin<br>action: number 枪械动作枚举(GunActionBan) GunActionBan<br>switch:bool是否开启 | ret: boolean 是否成功 |
| [GetViewMode](pages/apis/player.md#getviewmode) | 侧栏 | 获取视角模式 | uin: number 玩家Uin | ret: number / nil 视角模式(ViewPortType) |
| [GetRevivePoint](pages/apis/player.md#getrevivepoint) | 侧栏 | 获取复活点 | uin: number 玩家Uin<br>worldId: number / nil 星球ID | x: number / nil 方块x<br>y: number / nil 方块y<br>z: number / nil 方块z<br>worldId: number / nil 复活点所在星球ID |
| [GetRentCloudServerOwner](pages/apis/player.md#getrentcloudserverowner) | 侧栏 | 获取云房间房主 | 无 | uin: number / nil 房主玩家Uin |
| [RemovePlayer](pages/apis/player.md#removeplayer) | 侧栏 | 将玩家移出本局 | objid: number 玩家Uin | ret: boolean 是否成功 |
| [GetFriendList](pages/apis/player.md#getfriendlist) | 侧栏 | 获取好友列表 | uin: number 玩家Uin<br>index: number 起始索引<br>size: number 获取数量 | totalnum: number 好友总人数<br>friendlist: table 好友列表{..,{name = string,uin = number,headframe = string,live = bool},...},...} |
| [SetSettingEnable](pages/apis/player.md#setsettingenable) | 侧栏 | 设置游戏开关 | playerid: number 玩家Uin<br>itype: number 设置项(GameSetting) GameSetting<br>enable:bool是否开启 | ret: boolean 是否生效 |
| [SetSettingAbility](pages/apis/player.md#setsettingability) | 侧栏 | 设置游戏设置权限 | playerid: number 玩家Uin<br>itype: number 设置项(GameSetting) GameSetting<br>enable:bool是否允许修改 | ret: boolean 是否成功 |
| [RotateMainModel](pages/apis/player.md#rotatemainmodel) | 侧栏 | 旋转玩家模型 | uin: number 玩家Uin<br>yaw: number 水平角<br>pitch: number 俯仰角 | ret: boolean 是否成功 |
| [EnterGunState](pages/apis/player.md#entergunstate) | 侧栏 | 进入枪械状态 | objid: number 玩家Uin<br>state: number 枪械状态(GunActionState) GunActionState | bool: boolean 是否设置成功 |
| [LevelGunState](pages/apis/player.md#levelgunstate) | 侧栏 | 离开枪械状态 | objid: number 玩家Uin<br>state: number 枪械状态(GunActionState) GunActionState | bool: boolean 是否设置成功 |

<a id="apis-monster-monster"></a>

## Monster — 生物模块管理接口 Monster

来源：[生物模块管理接口 Monster](pages/apis/monster.md#getactorid)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [GetActorID](pages/apis/monster.md#getactorid) | 侧栏 | 获取生物类型ID | objid: number 生物objid | actorid: number / nil 生物defId |
| [GetActorName](pages/apis/monster.md#getactorname) | 侧栏 | 获取生物类型名称 | objid: number 生物objid | name: string / nil 生物类型名称 |
| [ReplaceActor](pages/apis/monster.md#replaceactor) | 侧栏 | 替换生物 | objidSrc: number 源对象ID<br>actorid: number / string 目标生物defId或资源id<br>replacehp:bool / nil 是否替换血量 | ret: number / nil 替换后的生物objid |
| [GetMonsterDefName](pages/apis/monster.md#getmonsterdefname) | 侧栏 | 获取生物名称 | actorid: number / string 生物类型ID或生物预制ID | name: string / nil 生物类型名字 |
| [GetMonsterDefLevelExp](pages/apis/monster.md#getmonsterdeflevelexp) | 侧栏 | 获取击杀掉落经验 | actorid: number / string 生物类型id或生物预制ID | exp: number / nil 掉落经验 |
| [SetMonsterDefLevelExp](pages/apis/monster.md#setmonsterdeflevelexp) | 侧栏 | 设置击杀掉落经验 | actorid: number / string 生物类型id或生物预制ID<br>levelExp: number 掉落经验 | ret:bool是否成功 |
| [ChangeAI](pages/apis/monster.md#changeai) | 侧栏 | 切换AI行为树 | objid: number 生物objid<br>treeid: string 行为树ID | ret:bool是否成功 |
| [CanSee](pages/apis/monster.md#cansee) | 侧栏 | 怪物是否可见目标 | objid: number 怪物对象ID<br>targetObjid: number 目标对象ID | result:bool是否可见 |
| [GetDropItemInfo](pages/apis/monster.md#getdropiteminfo) | 侧栏 | 获取生物的掉落物信息 | actorid: number / string 生物类型id或生物预制ID | ret: table / nil 掉落物信息数组（{itemId,num,odds}） |
| [SetTameTarget](pages/apis/monster.md#settametarget) | 侧栏 | 使生物被指定对象驯服 | objidA: number 生物对象ID<br>objidB: number 玩家对象ID | ret:bool是否成功 |
| [RandomActorID](pages/apis/monster.md#randomactorid) | 侧栏 | 随机获取生物类型ID | 无 | ret: number / nil 随机生物类型ID |
| [GetTamedOwnerID](pages/apis/monster.md#gettamedownerid) | 侧栏 | 获取驯养主ID | objid: number 生物对象ID | ownerId: number / nil 驯养主对象ID |
| [GetFacade](pages/apis/monster.md#getfacade) | 侧栏 | 获取生物外观 | monsterid: number / string 生物类型id或生物预制ID | model: string / nil 外观名 |
| [GetTags](pages/apis/monster.md#gettags) | 侧栏 | 获取生物标签组 | actorid: number / string 生物类型id或生物预制ID | ret: table / nil 标签组 |

<a id="apis-block-block"></a>

## Block — 方块模块管理接口 Block

来源：[方块模块管理接口 Block](pages/apis/block.md#issolidblock)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [IsSolidBlock](pages/apis/block.md#issolidblock) | 侧栏 | 判断是否为固体方块 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否为固体方块 |
| [IsLiquidBlock](pages/apis/block.md#isliquidblock) | 侧栏 | 判断是否为液体方块 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否为液体方块 |
| [IsAirBlock](pages/apis/block.md#isairblock) | 侧栏 | 判断是否为空气方块 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否为空气方块 |
| [GetBlockID](pages/apis/block.md#getblockid) | 侧栏 | 获取方块类型ID | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | id: number 方块类型ID |
| [DestroyBlock](pages/apis/block.md#destroyblock) | 侧栏 | 摧毁方块 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>dropitem: boolean 是否掉落物品(默认false)<br>worldId: number 星球id(默认当前主机所在星球)<br>btrigger: boolean 是否触发全局事件(默认true) | bool: boolean 是否成功 |
| [PlaceBlock](pages/apis/block.md#placeblock) | 侧栏 | 放置方块 | blockid: number / string 方块类型ID<br>x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>face: number 朝向(默认0)<br>color: number / string 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)<br>worldId: number 星球id(默认当前主机所在星球)<br>btrigger: boolean 是否触发全局事件(默认true) | bool: boolean 是否成功 |
| [ReplaceBlock](pages/apis/block.md#replaceblock) | 侧栏 | 替换方块 | blockid: number / string 方块类型ID<br>x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>face: number 朝向(默认0)<br>color: number / string 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)<br>worldId: number 星球id(默认当前主机所在星球)<br>btrigger: boolean 是否触发全局事件(默认true) | bool: boolean 是否成功 |
| [SetBlockData](pages/apis/block.md#setblockdata) | 侧栏 | 设置方块数据 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>data: number 方块数据<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [GetBlockData](pages/apis/block.md#getblockdata) | 侧栏 | 获取方块数据 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | num: number 方块data数据值 |
| [GetBlockDir](pages/apis/block.md#getblockdir) | 侧栏 | 获取方块朝向 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | num: number 方块朝向（FaceDir枚举） |
| [PlayAnim](pages/apis/block.md#playanim) | 侧栏 | 播放方块动作 | pos: table 位置坐标{x=x,y=y,z=z}<br>animid: number / string 动作ID<br>speed: number 播放速度(默认1)<br>loop: number 循环模式(AnimMode枚举) AnimMode<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [SetBlockSettingAttState](pages/apis/block.md#setblocksettingattstate) | 侧栏 | 设置方块属性状态 | blockid: number / string 方块类型ID<br>atttype: number 属性枚举(BlockLimits) BlockLimits<br>switch: boolean 是否开启<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [GetBlockSettingAttState](pages/apis/block.md#getblocksettingattstate) | 侧栏 | 获取方块属性状态 | blockid: number / string 方块类型ID<br>atttype: number 属性枚举(BlockLimits) BlockLimits<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否开启 |
| [GetBlockSwitchStatus](pages/apis/block.md#getblockswitchstatus) | 侧栏 | 获取功能方块开关状态 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否开启 |
| [SetBlockSwitchStatus](pages/apis/block.md#setblockswitchstatus) | 侧栏 | 设置功能方块开关状态 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>isactive: boolean 是否开启<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [GetBlockPowerStatus](pages/apis/block.md#getblockpowerstatus) | 侧栏 | 获取方块通电状态 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否通电 |
| [RandomBlockID](pages/apis/block.md#randomblockid) | 侧栏 | 随机获取方块ID | 无参数 | id: number 随机的方块类型ID |
| [GetBlockDefName](pages/apis/block.md#getblockdefname) | 侧栏 | 获取方块名称 | blockid: number / string 方块类型ID | name: string 方块名称 |
| [GetBlockDefDesc](pages/apis/block.md#getblockdefdesc) | 侧栏 | 获取方块描述 | blockid: number / string 方块类型ID | value: string 方块描述 |
| [ReplaceBluePrint](pages/apis/block.md#replaceblueprint) | 侧栏 | 放置蓝图 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>blueprint: string 蓝图资源ID<br>angle: number 旋转角度<br>mirror: boolean 是否镜像<br>placeMode: boolean 是否蓝图区域全部覆盖<br>worldId: number 星球id(默认当前星球) | bool: boolean 是否成功 |
| [PlayCrackEffect](pages/apis/block.md#playcrackeffect) | 侧栏 | 播放方块裂纹特效 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>process: number 进度(-1~10)<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [PlayDestroyEffect](pages/apis/block.md#playdestroyeffect) | 侧栏 | 播放方块损毁特效 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [GetBlockDropItemType](pages/apis/block.md#getblockdropitemtype) | 侧栏 | 获取方块掉落物信息 | blockid: number / string 方块ID<br>itype: number 类型（1手持敲方块，2手持道具正确，3手持道具不正确） | obj: table 掉落道具信息{itemid,itemnum,odds} 道具ID、数量、概率 |
| [GetBlockDropExp](pages/apis/block.md#getblockdropexp) | 侧栏 | 获取方块采集经验 | blockid: number / string 方块ID | num: number 经验值 |
| [SetBlockColor](pages/apis/block.md#setblockcolor) | 侧栏 | 设置方块颜色 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>color: number 颜色值<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [SetBlockDir](pages/apis/block.md#setblockdir) | 侧栏 | 设置方块方向 | x: number 位置X坐标<br>y: number 位置Y坐标<br>z: number 位置Z坐标<br>dir: number 方向值(FaceDir枚举) FaceDir<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [GetFacade](pages/apis/block.md#getfacade) | 侧栏 | 获取方块类型外观 | blockid: number / string 方块类型ID或方块预制ID | value: string 方块类型外观 |
| [SetBlockTextureColor](pages/apis/block.md#setblocktexturecolor) | 侧栏 | 设置方块纹理颜色 | blockid: number 方块ID<br>color:number:颜色值(0:还原默认颜色)<br>alpha: number 混合比例(0-100)<br>slotindex: number 材质槽索引(默认1) | bool: boolean 是否成功 |

<a id="apis-backpack-backpack"></a>

## Backpack — 背包模块管理接口 Backpack

来源：[背包模块管理接口 Backpack](pages/apis/backpack.md#setgriditem)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetGridItem](pages/apis/backpack.md#setgriditem) | 侧栏 | 设置背包格道具 | playerid: number 玩家ID<br>gridid: number 格子ID<br>itemid: number / string 道具类型<br>num: number 道具数量(默认1)<br>durability: number 耐久值(默认-1) | bool: boolean 是否成功 |
| [RemoveGridItem](pages/apis/backpack.md#removegriditem) | 侧栏 | 移除背包格道具 | playerid: number 玩家ID<br>gridid: number 格子ID<br>num: number 道具数量(默认全部移除) | bool: boolean 是否成功 |
| [RemoveGridItemByItemID](pages/apis/backpack.md#removegriditembyitemid) | 侧栏 | 通过道具ID移除背包道具 | playerid: number 玩家ID<br>itemid: number / string 道具类型<br>num: number 道具数量 | num: number 移除数量（num and num> 0 成功） |
| [ClearPack](pages/apis/backpack.md#clearpack) | 侧栏 | 清空背包栏 | playerid: number 玩家ID<br>bartype: number 快捷栏枚举(BackpackType) BackpackType | bool: boolean 是否成功 |
| [ClearAllPack](pages/apis/backpack.md#clearallpack) | 侧栏 | 清空全部背包 | playerid: number 玩家ID | bool: boolean 是否成功 |
| [MoveGridItem](pages/apis/backpack.md#movegriditem) | 侧栏 | 移动背包道具 | playerid: number 玩家ID<br>gridsrc: number 源格子ID<br>griddst: number 目标格子ID<br>num: number 道具数量(默认全部) | bool: boolean 是否成功 |
| [SwapGridItem](pages/apis/backpack.md#swapgriditem) | 侧栏 | 交换背包道具 | playerid: number 玩家ID<br>gridsrc: number 源格子ID<br>griddst: number 目标格子ID | bool: boolean 是否成功 |
| [EnoughSpaceForItem](pages/apis/backpack.md#enoughspaceforitem) | 侧栏 | 检查背包空间是否足够 | playerid: number 玩家ID<br>itemid: number / string 道具类型<br>num: number 道具数量(默认1) | bool: boolean 是否有足够空间 |
| [CalcSpaceNumForItem](pages/apis/backpack.md#calcspacenumforitem) | 侧栏 | 计算背包剩余空间 | playerid: number 玩家ID<br>itemid: number / string 道具类型 | num: number 可以存放的数量 |
| [HasItemByBackpackBar](pages/apis/backpack.md#hasitembybackpackbar) | 侧栏 | 检测背包是否持有道具 | playerid: number 玩家ID<br>bartype: number 快捷栏枚举(BackpackType) BackpackType<br>itemid: number / string 道具类型 | bool: boolean 是否持有<br>id: number 道具所在格子ID（如果持有） |
| [GetItemNumByBackpackBar](pages/apis/backpack.md#getitemnumbybackpackbar) | 侧栏 | 获取背包栏道具数量 | playerid: number 玩家ID<br>bartype: number 快捷栏枚举(BackpackType) BackpackType<br>itemid: number / string 道具类型 | num: number 道具总数量<br>ids: table 装有道具的格子ID数组 |
| [GetItemNum](pages/apis/backpack.md#getitemnum) | 侧栏 | 获取背包道具数量 | playerid: number 玩家ID<br>itemid: number / string 道具类型<br>isAddEquip: boolean 是否包含装备栏(默认True) | num: number 道具总数量<br>ids: table 装有道具的格子ID数组 |
| [GetGridItemID](pages/apis/backpack.md#getgriditemid) | 侧栏 | 获取背包格道具ID | playerid: number 玩家ID<br>gridid: number 格子ID (BackpackBeginIndex.Shortcut + 0 是快捷栏第一个格子) BackpackBeginIndex | itemid: number / string 道具类型<br>num: number 道具数量（无道具时数量为0，itemid为0） |
| [GetGridItemName](pages/apis/backpack.md#getgriditemname) | 侧栏 | 获取背包格道具名称 | playerid: number 玩家ID<br>gridid: number 格子ID | name: string 道具名称 |
| [AddItem](pages/apis/backpack.md#additem) | 侧栏 | 添加道具到背包 | playerid: number 玩家ID<br>itemid: number / string 道具类型<br>num: number 道具数量<br>prioritytype: number 优先存放位置（1优先快捷栏，2优先背包栏，默认1） | num: number 成功添加的数量 |
| [DiscardItem](pages/apis/backpack.md#discarditem) | 侧栏 | 丢弃背包格道具 | playerid: number 玩家ID<br>gridid: number 格子ID<br>num: number 道具数量<br>ablePick: boolean 是否允许拾取 | bool: boolean 是否成功 |
| [DiscardItemByID](pages/apis/backpack.md#discarditembyid) | 侧栏 | 通过道具ID丢弃道具 | playerid: number 玩家ID<br>itemid: number / string 道具ID<br>itemnum: number 道具数量 | bool: boolean 是否成功 |
| [ActEquipUpByResID](pages/apis/backpack.md#actequipupbyresid) | 侧栏 | 穿上装备 | playerid: number 玩家ID<br>itemid: number / string 道具类型<br>frompos: number 格子ID（可不传，如果不为nil则必须和itemid一致） | bool: boolean 是否成功 |
| [ActEquipOffByEquipID](pages/apis/backpack.md#actequipoffbyequipid) | 侧栏 | 脱下装备 | playerid: number 玩家ID<br>grid: number 装备栏ID（EquipStartIndex + EquipSlotType.Head是装备栏第一个格子，EquipSlotType.Weapon无效） EquipSlotType<br>togrid: number 目标格子ID（可不传，如果不为nil则必须是空格子） | bool: boolean 是否成功 |
| [ActDestructEquip](pages/apis/backpack.md#actdestructequip) | 侧栏 | 销毁装备 | playerid: number 玩家ID<br>grid: number 装备栏ID（EquipStartIndex + EquipSlotType.Head是装备栏第一个格子，EquipSlotType.Weapon无效） EquipSlotType | bool: boolean 是否成功 |
| [CreateItem](pages/apis/backpack.md#createitem) | 侧栏 | 创建道具到背包 | objid: number 玩家ID<br>itemid: number / string 道具类型<br>itemnum: number 道具数量<br>ipos: number 优先存放的位置 | bool: boolean 是否成功 |
| [PlayShortCutIxParticle](pages/apis/backpack.md#playshortcutixparticle) | 侧栏 | 手持道具播放粒子特效 | playerid: number 玩家ID<br>effectids: number / string / table 特效ID或特效名称或ID数组<br>offset: table 偏移向量{x,y,z}<br>rot: table 旋转向量{x,y,z}<br>scale: table 缩放向量{x,y,z} | bool: boolean 是否成功 |
| [StopShortCutIxEffect](pages/apis/backpack.md#stopshortcutixeffect) | 侧栏 | 手持道具停止特效 | playerid: number 玩家ID<br>effectids: number / string / table 特效ID或特效名称或ID数组 | bool: boolean 是否成功 |
| [PlayShortCutItemParticle](pages/apis/backpack.md#playshortcutitemparticle) | 侧栏 | 手持指定道具播放粒子特效 | playerid: number 玩家ID<br>itemid: number 道具类型<br>effectids: number / string / table 特效ID或特效名称或ID数组<br>offset: table 偏移向量{x,y,z}<br>rot: table 旋转向量{x,y,z}<br>scale: table 缩放向量{x,y,z} | bool: boolean 是否成功 |
| [StopShortCutItemEffect](pages/apis/backpack.md#stopshortcutitemeffect) | 侧栏 | 手持指定道具停止特效 | playerid: number 玩家ID<br>itemid: number 道具类型<br>effectids: number / string / table 特效ID或特效名称或ID数组 | bool: boolean 是否成功 |
| [GetGridInfos](pages/apis/backpack.md#getgridinfos) | 侧栏 | 批量获取背包格信息 | playerid: number 玩家ID<br>begingridId: number 开始格子ID<br>endgridId: number 结束格子ID | value: string 格子信息字符串（nil表示失败，否则成功） |
| [LoadGridInfos](pages/apis/backpack.md#loadgridinfos) | 侧栏 | 加载背包和快捷栏格子信息数据 | playerid: number 玩家ID<br>gridinfo: string 格子信息字符串（由GetGridInfos返回） | bool: boolean 是否成功 |
| [DecodeGridInfo](pages/apis/backpack.md#decodegridinfo) | 侧栏 | 解析格子信息 | str: string GetGridInfos打包字符串 | obj: table 解析后的数组（数组元素包含index格子ID、info格子详细信息、itemid物品ID、num数量，nil表示解析失败） |
| [EncodeTableGridInfo](pages/apis/backpack.md#encodetablegridinfo) | 侧栏 | 打包格子信息 | infos: table DecodeGridInfo解析后的数据 | value: string 打包后的字符串（nil表示打包失败，否则成功） |
| [SetGridsLock](pages/apis/backpack.md#setgridslock) | 侧栏 | 设置背包格锁定状态 | playerid: number 玩家ID<br>begingridId: number 开始格子ID<br>endgridId: number 结束格子ID<br>lock: boolean 是否锁定（true锁定，false解锁） | bool: boolean 是否成功 |
| [ClearGrids](pages/apis/backpack.md#cleargrids) | 侧栏 | 批量清理背包格 | playerid: number 玩家ID<br>begingridId: number 开始格子ID<br>endgridId: number 结束格子ID | bool: boolean 是否成功 |
| [SetBackPackNum](pages/apis/backpack.md#setbackpacknum) | 侧栏 | 设置背包数量 | playerid: number 玩家ID<br>num: number 背包格子数量（范围0-100） | bool: boolean 是否成功 |
| [GetAllBackPackInstanceIds](pages/apis/backpack.md#getallbackpackinstanceids) | 侧栏 | 获取背包所有道具实例ID | playerid: number 玩家ID<br>bartype: number 快捷栏枚举(BackpackType) BackpackType | ids: table 道具实例ID数组 |
| [CreateItemInstInBackpack](pages/apis/backpack.md#createiteminstinbackpack) | 侧栏 | 创建道具实例到背包 | playerid: number 玩家Uin<br>itemid: number / string 道具ID<br>gridIndex: number / nil 格子索引（nil表示自动选择） | id: string 道具实例ID |
| [CreateGunInBackpack](pages/apis/backpack.md#createguninbackpack) | 侧栏 | 创建枪械到背包 | playerid: number 玩家Uin<br>itemid: number / string 道具ID<br>gridIndex: number / nil 格子索引（nil表示自动选择） | id: string 道具实例ID |
| [GetInstIdByGridIndex](pages/apis/backpack.md#getinstidbygridindex) | 侧栏 | 根据背包索引获取道具实例ID | playerid: number 玩家Uin<br>gridIndex: number 背包索引 | id: string 道具实例ID |
| [GetGunInstIdInBackpack](pages/apis/backpack.md#getguninstidinbackpack) | 侧栏 | 获取背包所有枪械实例ID | playerid: number 玩家Uin | ids: table 枪械实例ID数组 |
| [IsLock](pages/apis/backpack.md#islock) | 侧栏 | 获取背包格是否锁定 | playerid: number 玩家Uin<br>gridIndex: number 格子索引 | bool: boolean 是否锁定（参数错误返回true） |
| [GetGridAttr](pages/apis/backpack.md#getgridattr) | 侧栏 | 获取背包格属性 | playerid: number 玩家ID<br>gridid: number 格子ID<br>attr: number 属性枚举(GridAttr) GridAttr | num: number 属性值 |
| [SetGridAttr](pages/apis/backpack.md#setgridattr) | 侧栏 | 设置背包格属性 | playerid: number 玩家ID<br>gridid: number 格子ID<br>attr: number 属性枚举(GridAttr) GridAttr<br>value: number 属性值 | bool: boolean 是否成功 |

<a id="apis-customui-customui"></a>

## CustomUI — 界面模块管理接口 CustomUI

来源：[界面模块管理接口 CustomUI](pages/apis/customui.md#settext)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetText](pages/apis/customui.md#settext) | 侧栏 | 设置文本元件内容 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>text: string 文本内容<br>animid: number 动画ID(可选)<br>time: number 动画时长(可选)<br>mode: number 播放模式(可选)<br> | bool: boolean 是否设置成功 |
| [SetTexture](pages/apis/customui.md#settexture) | 侧栏 | 设置元件图案纹理 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>url: string 图片资源ID | bool: boolean 是否设置成功 |
| [SetSize](pages/apis/customui.md#setsize) | 侧栏 | 设置元件大小 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>width: number 元件宽度<br>height: number 元件高度 | bool: boolean 是否设置成功 |
| [SetFontSize](pages/apis/customui.md#setfontsize) | 侧栏 | 设置文本元件字体大小 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>size: number 字体大小 | bool: boolean 是否设置成功 |
| [SetColor](pages/apis/customui.md#setcolor) | 侧栏 | 设置元件颜色 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>color: number 颜色值(0xFFFFFF) | bool: boolean 是否设置成功 |
| [ShowElement](pages/apis/customui.md#showelement) | 侧栏 | 显示元件 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>effectid: number 动画ID(可选)<br>time: number 动画时长(可选) | bool: boolean 是否设置成功 |
| [HideElement](pages/apis/customui.md#hideelement) | 侧栏 | 隐藏元件 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>effectid: number 动画ID(可选)<br>time: number 动画时长(可选) | bool: boolean 是否设置成功 |
| [RotateElement](pages/apis/customui.md#rotateelement) | 侧栏 | 旋转元件 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>rotate: number 旋转角度 | bool: boolean 是否设置成功 |
| [SetAlpha](pages/apis/customui.md#setalpha) | 侧栏 | 设置透明度 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>alpha: number 透明度(0~100) | bool: boolean 是否设置成功 |
| [SetState](pages/apis/customui.md#setstate) | 侧栏 | 设置界面状态 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>pageIndex: string 状态ID<br>easeType: number 缓动类型(Easing)(可选) Easing<br>time: number 过渡时长(可选) | bool: boolean 是否设置成功 |
| [SetPosition](pages/apis/customui.md#setposition) | 侧栏 | 设置元件位置 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>x: number X坐标值<br>y: number Y坐标值 | bool: boolean 是否设置成功 |
| [SetScale](pages/apis/customui.md#setscale) | 侧栏 | 设置元件缩放 | objid: number 玩家/对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>x: number X缩放<br>y: number Y缩放 | bool: boolean 是否设置成功 |
| [GetItemIcon](pages/apis/customui.md#getitemicon) | 侧栏 | 获取道具图标 | itemid: number / string 道具类型ID/预制ID | icon: string 道具图标标识；失败返回"" |
| [GetMonsterObjIcon](pages/apis/customui.md#getmonsterobjicon) | 侧栏 | 获取生物图标(对象) | objid: number 对象ID | icon: string 生物图标标识；无效返回"" |
| [GetMonsterIcon](pages/apis/customui.md#getmonstericon) | 侧栏 | 获取生物图标(类型) | actorid: number / string 生物类型ID/预制ID | icon: string 生物图标标识；无效返回"" |
| [GetStatusIcon](pages/apis/customui.md#getstatusicon) | 侧栏 | 获取状态图标 | buffid: number / string 状态ID/预制ID | icon: string 状态图标标识；无效返回""或nil |
| [GetBlockIcon](pages/apis/customui.md#getblockicon) | 侧栏 | 获取方块图标 | blockid: number / string 方块类型ID/预制ID | icon: string 方块图标标识；无效返回"" |
| [GetRoleIcon](pages/apis/customui.md#getroleicon) | 侧栏 | 获取角色图标 | playerid: number 玩家ID | icon: string 角色图标标识；失败返回nil |
| [GetRoleHeadIcon](pages/apis/customui.md#getroleheadicon) | 侧栏 | 获取角色头像图标 | playerid: number 玩家ID | icon: string 头像图标标识 |
| [GetShortcutIcon](pages/apis/customui.md#getshortcuticon) | 侧栏 | 获取快捷栏图标 | playerid: number 玩家ID<br>ix: number 快捷栏索引(1-8) | icon: string 道具图标标识；失败返回nil |
| [SmoothMoveTo](pages/apis/customui.md#smoothmoveto) | 侧栏 | 元件平滑移动到指定位置 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 执行时间(需大于0)<br>x: number X坐标(可选)<br>y: number Y坐标(可选) | bool: boolean 是否设置成功 |
| [SmoothMoveBy](pages/apis/customui.md#smoothmoveby) | 侧栏 | 元件平滑移动相对距离 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 执行时间(需大于0)<br>x: number X方向距离<br>y: number Y方向距离 | bool: boolean 是否设置成功 |
| [SmoothScaleTo](pages/apis/customui.md#smoothscaleto) | 侧栏 | 元件平滑缩放到指定尺寸 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 执行时间(需大于0)<br>w: number 宽度(可选)<br>h: number 高度(可选) | bool: boolean 是否设置成功 |
| [SmoothScaleBy](pages/apis/customui.md#smoothscaleby) | 侧栏 | 元件平滑改变相对宽高 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 执行时间(需大于0)<br>w: number 宽度增量<br>h: number 高度增量 | bool: boolean 是否设置成功 |
| [SmoothScaleByEx](pages/apis/customui.md#smoothscalebyex) | 侧栏 | 元件平滑缩放(扩展) | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 执行时间(需大于0)<br>x: number X缩放值<br>y: number Y缩放值<br>delayTime: number 延迟时间(可选)<br>easeType: number 缓动枚举(Easing,可选) Easing | bool: boolean 是否设置成功 |
| [SmoothRotateTo](pages/apis/customui.md#smoothrotateto) | 侧栏 | 元件平滑旋转到指定角度 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 执行时间(需大于0)<br>angle: number 角度值 | bool: boolean 是否设置成功 |
| [SmoothRotateBy](pages/apis/customui.md#smoothrotateby) | 侧栏 | 元件平滑旋转相对角度 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 执行时间(需大于0)<br>angle: number 角度增量 | bool: boolean 是否设置成功 |
| [PlayElementAnim](pages/apis/customui.md#playelementanim) | 侧栏 | 播放元件动画 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>animid: number 动画ID<br>time: number 单次执行时间(需大于0)<br>mode: number 播放模式(ViedoPlayMode) ViedoPlayMode<br>easetype: number 缓动类型(Easing,可选) Easing<br>delaytime: number 延迟播放时间(可选)<br>endvalue: number / table 动画结束值(可选) | bool: boolean 是否设置成功 |
| [StopAnim](pages/apis/customui.md#stopanim) | 侧栏 | 停止元件动画 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>itype: number 停止类型(0全部/1指定元件) | bool: boolean 是否设置成功 |
| [SetLoaderModel](pages/apis/customui.md#setloadermodel) | 侧栏 | 设置装载器模型 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>modleName: string 模型名称(如ItemInstance_xxx/avator_xxx等) stance | bool: boolean 是否设置成功 |
| [SetLoaderModelScale](pages/apis/customui.md#setloadermodelscale) | 侧栏 | 设置装载器模型缩放 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>modlescale: number 缩放大小 | bool: boolean 是否设置成功 |
| [SetLoaderModelDir](pages/apis/customui.md#setloadermodeldir) | 侧栏 | 设置装载器模型方向 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>yaw: number 水平角度(角度制) | bool: boolean 是否设置成功 |
| [SetLoaderModelPosition](pages/apis/customui.md#setloadermodelposition) | 侧栏 | 设置装载器模型位置 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>x: number x坐标<br>y: number y坐标<br>z: number z坐标 | bool: boolean 是否设置成功 |
| [SetLoaderModelAct](pages/apis/customui.md#setloadermodelact) | 侧栏 | 设置装载器模型动画 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>animid: number / string 动画ID<br>playmode: number 播放模式(AnimMode) AnimMode<br>speed: number 播放速度(0~1) | bool: boolean 是否设置成功 |
| [TurnSliderToPos](pages/apis/customui.md#turnslidertopos) | 侧栏 | 滑动列表跳转到位置 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>x: number X坐标值<br>y: number Y坐标值 | bool: boolean 是否设置成功 |
| [SetSliderDir](pages/apis/customui.md#setsliderdir) | 侧栏 | 设置滑动列表滑动方式 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>dir: number 滑动方式(0仅左右/1仅上下/2自由滑动) | bool: boolean 是否设置成功 |
| [SetSliderBarImg](pages/apis/customui.md#setsliderbarimg) | 侧栏 | 设置滑动条图案 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>url: string 图片资源ID/链接 | bool: boolean 是否设置成功 |
| [SetRelationPosition](pages/apis/customui.md#setrelationposition) | 侧栏 | 设置元件相对位置 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>v: number 水平偏移枚举(HorizontalOffset) HorizontalOffset<br>xOffset: number X偏移值<br>xUnits: number 单位枚举(PixelUnits) PixelUnits<br>h: number 垂直偏移枚举(VerticalOffset) VerticalOffset<br>yOffset: number Y偏移值<br>yUnits: number 单位枚举(PixelUnits) PixelUnits | bool: boolean 是否设置成功 |
| [SetRelationSize](pages/apis/customui.md#setrelationsize) | 侧栏 | 设置元件相对大小 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>width: number 宽度值<br>widthUnits: number 单位枚举(PixelUnits) PixelUnits<br>height: number 高度值<br>heightUnits: number 单位枚举(PixelUnits) PixelUnits | bool: boolean 是否设置成功 |
| [CreateElement](pages/apis/customui.md#createelement) | 侧栏 | 动态创建元件 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementType: number 元件类型枚举(ElementType) ElementType | elementid: string 新建元件ID；失败返回nil/false |
| [CloneElement](pages/apis/customui.md#cloneelement) | 侧栏 | 克隆元件 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 被克隆元件ID | elementid: string 克隆元件ID；失败返回nil/false |
| [ChangeParent](pages/apis/customui.md#changeparent) | 侧栏 | 修改元件父元件 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>parentElementid: string 父元件ID | bool: boolean 是否设置成功 |
| [SetProgressBarValue](pages/apis/customui.md#setprogressbarvalue) | 侧栏 | 设置进度条值 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>itype: number 类型枚举(ProgressVal) ProgressVal<br>value: number 设定值 | bool: boolean 是否设置成功 |
| [GetProgressBarValue](pages/apis/customui.md#getprogressbarvalue) | 侧栏 | 获取进度条值 | reportid: number 上报ID<br>playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID | bool: boolean 是否上报成功 |
| [SetProgressBarResId](pages/apis/customui.md#setprogressbarresid) | 侧栏 | 设置进度条纹理 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>itype: number 类型枚举(ProgressImg) ProgressImg<br>url: string 图片资源ID | bool: boolean 是否设置成功 |
| [SmoothChangeProgress](pages/apis/customui.md#smoothchangeprogress) | 侧栏 | 进度条文本平滑变化 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>bval: number 开始值<br>eval: number 结束值<br>time: number 执行时间 | bool: boolean 是否触发成功(无显式返回值时为nil) |
| [SetSpineAnimID](pages/apis/customui.md#setspineanimid) | 侧栏 | 设置Spine动画ID | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>animid: number 内置动画ID<br>animindex: number 动画序列<br>playmode: number 播放模式(ViedoPlayMode) ViedoPlayMode | bool: boolean 是否设置成功 |
| [SmoothIncreaseProgress](pages/apis/customui.md#smoothincreaseprogress) | 侧栏 | 进度条文本平滑变化(增减) | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>time: number 时长<br>ptype: number 类型(1增加/2减小/3变化至)<br>value: number 变化值 | bool: boolean 是否设置成功 |
| [SetFloatDamageTxt](pages/apis/customui.md#setfloatdamagetxt) | 侧栏 | 设置浮动伤害文本 | playerid: number 玩家ID<br>elementid: string 元件ID<br>objid: number 对象ID<br>text: string 文本<br>color: number 颜色(可选)<br>offsetx: number X偏移(可选)<br>offsety: number Y偏移(可选)<br>movex: number 移动X(可选)<br>movey: number 移动Y(可选)<br>showtime: number 显示时长(可选)<br>movex2: number 移动X2(可选)<br>movey2: number 移动Y2(可选)<br>showtime2: number 显示时长2(可选) | bool: boolean 是否设置成功 |
| [GetScreenSize](pages/apis/customui.md#getscreensize) | 侧栏 | 获取屏幕分辨率 | playerid: number 玩家ID | Width: number 屏幕宽度<br>Height: number 屏幕高度 |
| [DeleteElement](pages/apis/customui.md#deleteelement) | 侧栏 | 删除UI元件 | playerid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID | bool: boolean 是否删除成功 |
| [SetBeaconBandPos](pages/apis/customui.md#setbeaconbandpos) | 侧栏 | 设置信标位置 | playerid: number 玩家ID<br>elementid: string 元件ID<br>bandPosX: number x坐标<br>bandPosY: number y坐标<br>bandPosZ: number z坐标<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID） | bool: boolean 是否设置成功 |
| [SetBeaconObjId](pages/apis/customui.md#setbeaconobjid) | 侧栏 | 设置信标对象 | playerid: number 玩家ID<br>elementid: string 元件ID<br>objId: number 对象ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID） | bool: boolean 是否设置成功 |
| [SetBeaconOffset](pages/apis/customui.md#setbeaconoffset) | 侧栏 | 设置信标偏移 | playerid: number 玩家ID<br>elementid: string 元件ID<br>offsetX: number x偏移<br>offsetY: number y偏移<br>offsetZ: number z偏移<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID） | bool: boolean 是否设置成功 |
| [SetBeaconClampType](pages/apis/customui.md#setbeaconclamptype) | 侧栏 | 设置信标限制范围 | playerid: number 玩家ID<br>elementid: string 元件ID<br>clampRange: number 限制类型<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID） | bool: boolean 是否设置成功 |
| [SetBeaconRadius](pages/apis/customui.md#setbeaconradius) | 侧栏 | 设置信标半径 | playerid: number 玩家ID<br>elementid: string 元件ID<br>radius: number 半径<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID） | bool: boolean 是否设置成功 |
| [SetBeaconMargin](pages/apis/customui.md#setbeaconmargin) | 侧栏 | 设置信标矩形范围 | playerid: number 玩家ID<br>elementid: string 元件ID<br>horizontalMargin: number 水平边距<br>verticalMargin: number 垂直边距<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID） | bool: boolean 是否设置成功 |
| [SetMoveState](pages/apis/customui.md#setmovestate) | 侧栏 | 元件进入跟随状态 | objid: number 玩家ID<br>uiid: string / number UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）<br>elementid: string 元件ID<br>state: boolean 是否跟随，关闭后保留当前位置 | bool: boolean 是否设置成功 |

<a id="apis-graphics-graphics"></a>

## Graphics — 图文信息模块管理接口 Graphics

来源：[图文信息模块管理接口 Graphics](pages/apis/graphics.md#makegraphicstext)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [MakeGraphicsText](pages/apis/graphics.md#makegraphicstext) | 侧栏 | 创建文字板信息 | title: string 文本内容<br>font: number 字体大小<br>apha: number 不透明度<br>itype: number 文字板ID<br>autoWrap: number 是否自动换行(默认1) | obj: table 文字板信息表；失败返回nil |
| [MakeflotageText](pages/apis/graphics.md#makeflotagetext) | 侧栏 | 创建漂浮文字信息 | title: string 文本内容<br>font: number 字体大小<br>itype: number 漂浮文字ID | obj: table 漂浮文字信息表；失败返回nil |
| [MakeGraphicsProgress](pages/apis/graphics.md#makegraphicsprogress) | 侧栏 | 创建进度条信息 | v1: number 当前值<br>v2: number 最大值<br>color: number / string 颜色值(0xFFFFFF)<br>itype: number 进度条ID | obj: table 进度条信息表；失败返回nil |
| [MakeGraphicsArrowToPos](pages/apis/graphics.md#makegraphicsarrowtopos) | 侧栏 | 生成指向位置的箭头数据 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>size: number 缩放值(可选)<br>color: number / string 颜色值(0xFFFFFF)<br>itype: number 箭头ID | obj: table 箭头信息表；失败返回nil |
| [MakeGraphicsLineToPos](pages/apis/graphics.md#makegraphicslinetopos) | 侧栏 | 生成指向位置的线数据 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>size: number 缩放值(可选)<br>color: number / string 颜色值(0xFFFFFF)<br>itype: number 线ID | obj: table 线信息表；失败返回nil |
| [MakeGraphicsNavPathToPos](pages/apis/graphics.md#makegraphicsnavpathtopos) | 侧栏 | 生成寻路引导线数据 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>itype: number 线ID<br>tCanSeePlayers: table 可见玩家数组(不传或者为空就是全可见) | obj: table 寻路线信息表 |
| [MakeGraphicsSurfaceToPos](pages/apis/graphics.md#makegraphicssurfacetopos) | 侧栏 | 生成指向位置的面数据 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>size: number 缩放值(可选)<br>color: number / string 颜色值(0xFFFFFF)<br>itype: number 面ID | obj: table 面信息表；失败返回nil |
| [MakeGraphicsArrowToActor](pages/apis/graphics.md#makegraphicsarrowtoactor) | 侧栏 | 生成指向对象的箭头数据 | objid: number 对象ID<br>size: number 缩放值(可选)<br>color: number / string 颜色值(0xFFFFFF)<br>itype: number 箭头ID | obj: table 箭头信息表；失败返回nil |
| [MakeGraphicsLineToActor](pages/apis/graphics.md#makegraphicslinetoactor) | 侧栏 | 生成指向对象的线数据 | objid:number:对象数据,size:number:缩放值,color:number:颜色值(0xFFFFFF),itype:number:线ID | info: table 线信息内容 |
| [MakeGraphicsSurfaceToActor](pages/apis/graphics.md#makegraphicssurfacetoactor) | 侧栏 | 生成指向对象的面数据 | objid:number:对象数据,size:number:缩放值,color:number:颜色值(0xFFFFFF),itype:number:面ID | info: table 面信息内容 |
| [MakeGraphicsImage](pages/apis/graphics.md#makegraphicsimage) | 侧栏 | 生成图片信息 | imgid: string 图片资源ID<br>scale: number 缩放值(可选)<br>apha: number 透明度(0~100,可选)<br>itype: number 图片ID | obj: table 图片信息表；参数无效返回nil |
| [CreateGraphicsTxtByPos](pages/apis/graphics.md#creategraphicstxtbypos) | 侧栏 | 在位置上创建图文 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>graphicInfo: table 图文信息(MakeGraphicsText等) GraphicsT<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选)<br>worldId: number 星球ID(可选) | id: number 图文实例ID；失败返回nil |
| [CreateGraphicsTxtByActor](pages/apis/graphics.md#creategraphicstxtbyactor) | 侧栏 | 在生物身上创建文字板 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offest: number 方向偏移距离<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选) | id: number 图文实例ID；失败返回nil |
| [CreateflotageTextByPos](pages/apis/graphics.md#createflotagetextbypos) | 侧栏 | 在位置上创建漂浮文字 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>info: table 图文信息(MakeflotageText)<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选)<br>worldId: number 星球ID(可选) | id: number 图文实例ID；失败返回nil |
| [CreateflotageTextByActor](pages/apis/graphics.md#createflotagetextbyactor) | 侧栏 | 在生物身上创建漂浮文字 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offest: number 方向偏移距离<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选) | id: number 图文实例ID；失败返回nil |
| [CreateGraphicsProgressByPos](pages/apis/graphics.md#creategraphicsprogressbypos) | 侧栏 | 在位置上创建进度条 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>info: table 图文信息(MakeGraphicsProgress) Graphics<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选)<br>worldId: number 星球ID(可选) | id: number 图文实例ID；失败返回nil |
| [CreateGraphicsProgressByActor](pages/apis/graphics.md#creategraphicsprogressbyactor) | 侧栏 | 在生物身上创建进度条 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offest: number 方向偏移距离<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选) | id: number 图文实例ID；失败返回nil |
| [RemoveGraphicsByPos](pages/apis/graphics.md#removegraphicsbypos) | 侧栏 | 删除位置上的图文 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>itype: number 图文实例ID<br>graphType: number 图文类型枚举(Graphics) Graphics<br>worldId: number 星球ID(可选) | bool: boolean 是否删除成功 |
| [RemoveGraphicsByObjID](pages/apis/graphics.md#removegraphicsbyobjid) | 侧栏 | 删除生物的图文 | objid: number 对象ID<br>itype: number 图文实例ID<br>graphType: number 图文类型枚举(Graphics) Graphics | bool: boolean 是否删除成功 |
| [UpdateGraphicsTextById](pages/apis/graphics.md#updategraphicstextbyid) | 侧栏 | 更新文字板内容 | graphid: number 图文实例ID<br>title: string 文本内容<br>fontsize: number 字体大小<br>apha: number 不透明度<br>isync: boolean 是否同步到客机(可选) | bool: boolean 是否更新成功 |
| [UpdateGraphicsProgressById](pages/apis/graphics.md#updategraphicsprogressbyid) | 侧栏 | 更新进度条进度 | graphid: number 图文实例ID<br>val1: number 当前值<br>val2: number 最大值<br>isync: boolean 是否同步到客机(可选) | bool: boolean 是否更新成功 |
| [CreateGraphicsArrowByActorToPos](pages/apis/graphics.md#creategraphicsarrowbyactortopos) | 侧栏 | 生物指向位置箭头 | objid: number 对象ID<br>info: table 图文信息(MakeGraphicsArrowToPos等) Graphics<br>dir: table 方向{x,y,z}<br>offset: number 方向偏移距离 | bool: boolean 是否创建成功 |
| [CreateGraphicsArrowByActorToActor](pages/apis/graphics.md#creategraphicsarrowbyactortoactor) | 侧栏 | 生物指向生物箭头 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offset: number 方向偏移距离 | bool: boolean 是否创建成功 |
| [CreateGraphicsArrowByPosToPos](pages/apis/graphics.md#creategraphicsarrowbypostopos) | 侧栏 | 位置指向位置箭头 | pos: table 位置坐标{x,y,z}<br>info: table 图文信息<br>worldId: number 星球ID(可选) | bool: boolean 是否创建成功 |
| [CreateGraphicsArrowByPosToActor](pages/apis/graphics.md#creategraphicsarrowbypostoactor) | 侧栏 | 位置指向生物箭头 | pos: table 位置坐标{x,y,z}<br>info: table 图文信息<br>worldId: number 星球ID(可选) | bool: boolean 是否创建成功 |
| [CreateGraphicsLineByActorToPos](pages/apis/graphics.md#creategraphicslinebyactortopos) | 侧栏 | 生物到位置线 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offset: number 方向偏移距离 | bool: boolean 是否创建成功 |
| [CreateGraphicsNavPathByActorToPos](pages/apis/graphics.md#creategraphicsnavpathbyactortopos) | 侧栏 | 生物到位置寻路引导线 | objid: number 对象ID<br>info: table 图文信息(含pos、id、tCanSeePlayers等) Player<br>dir: table 方向{x,y,z}<br>offset: number 方向偏移距离 | bool: boolean 是否创建成功 |
| [CreateGraphicsLineByActorToActor](pages/apis/graphics.md#creategraphicslinebyactortoactor) | 侧栏 | 生物到生物线 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offset: number 方向偏移距离 | bool: boolean 是否创建成功 |
| [CreateGraphicsLineByPosToPos](pages/apis/graphics.md#creategraphicslinebypostopos) | 侧栏 | 位置到位置线 | pos: table 位置坐标{x,y,z}<br>info: table 图文信息<br>worldId: number 星球ID(可选) | bool: boolean 是否创建成功 |
| [CreateGraphicsLineByPosToActor](pages/apis/graphics.md#creategraphicslinebypostoactor) | 侧栏 | 位置到生物线 | pos: table 位置坐标{x,y,z}<br>info: table 图文信息<br>worldId: number 星球ID(可选) | bool: boolean 是否创建成功 |
| [CreateGraphicsSurfaceByActorToPos](pages/apis/graphics.md#creategraphicssurfacebyactortopos) | 侧栏 | 生物到位置面 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offset: number 方向偏移距离 | bool: boolean 是否创建成功 |
| [CreateGraphicsSurfaceByActorToActor](pages/apis/graphics.md#creategraphicssurfacebyactortoactor) | 侧栏 | 生物到生物面 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offset: number 方向偏移距离 | bool: boolean 是否创建成功 |
| [CreateGraphicsSurfaceByPosToPos](pages/apis/graphics.md#creategraphicssurfacebypostopos) | 侧栏 | 位置到位置面 | pos: table 位置坐标{x,y,z}<br>info: table 图文信息<br>worldId: number 星球ID(可选) | bool: boolean 是否创建成功 |
| [CreateGraphicsSurfaceByPosToActor](pages/apis/graphics.md#creategraphicssurfacebypostoactor) | 侧栏 | 位置到生物面 | pos: table 位置坐标{x,y,z}<br>info: table 图文信息<br>worldId: number 星球ID(可选) | bool: boolean 是否创建成功 |
| [ReplaceAllGraphics](pages/apis/graphics.md#replaceallgraphics) | 侧栏 | 迁移所有图文到目标对象 | srcObjid: number 源对象ID<br>desObjid: number 目标对象ID | bool: boolean 是否迁移成功 |
| [CreateGraphicsImageByPos](pages/apis/graphics.md#creategraphicsimagebypos) | 侧栏 | 在位置上创建图像 | x: number 方块X<br>y: number 方块Y<br>z: number 方块Z<br>info: table 图文信息(MakeGraphicsImage) Graphics<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选)<br>worldId: number 星球ID(可选) | bool: boolean 是否创建成功 |
| [CreateGraphicsImageByActor](pages/apis/graphics.md#creategraphicsimagebyactor) | 侧栏 | 在生物上创建图像 | objid: number 对象ID<br>info: table 图文信息<br>dir: table 方向{x,y,z}<br>offest: number 方向偏移距离<br>x2: number X偏移(可选)<br>y2: number Y偏移(可选) | bool: boolean 是否创建成功 |
| [GetInnerGraphicsOffset](pages/apis/graphics.md#getinnergraphicsoffset) | 侧栏 | 获取内嵌图文偏移高度 | tuin: number 玩家Uin<br>itype: number 类型(PlayerNameType) PlayerNameType<br>callback:function回调函数(参数为高度值) | 无返回值(结果通过callback回调) |
| [CreateBrushByPos](pages/apis/graphics.md#createbrushbypos) | 侧栏 | 在位置上创建笔刷 | pos: table 位置坐标{x,y,z}<br>dim: table 尺寸{x,y,z}<br>color: number / string 颜色值(0xFFFFFF)<br>showuin: number 显示玩家Uin(0全部)<br>itype: number 类别ID<br>worldId: number 星球ID(可选) | id: number 笔刷实例ID；失败返回false |
| [RemoveGraphicsByGraphicsID](pages/apis/graphics.md#removegraphicsbygraphicsid) | 侧栏 | 按ID删除图文 | objid: number 图文实例ID | bool: boolean 是否删除成功 |

<a id="apis-area-area"></a>

## Area — 区域模块管理接口 Area

来源：[区域模块管理接口 Area](pages/apis/area.md#createareaprefab)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [CreateAreaPrefab](pages/apis/area.md#createareaprefab) | 侧栏 | 创建区域对象 | pos: table 区域底部中心位置<br>size: table 区域大小<br>worldId: number 星球id(默认当前主机所在星球) | obj: table 区域对象<br>id: number 区域对象ID |
| [GetAreaUuidByObjId](pages/apis/area.md#getareauuidbyobjid) | 侧栏 | 通过区域对象ID获取区域uuid | objId: number 区域对象ID | id: number 区域uuid |
| [CreateAreaRectByRange](pages/apis/area.md#createarearectbyrange) | 侧栏 | 创建矩形区域 | posBeg: table 区域起始坐标<br>posEnd: table 区域结束坐标<br>btmp: boolean 是否是临时区域<br>worldId: number 星球id(默认当前主机所在星球) | id: number 区域ID |
| [DestroyArea](pages/apis/area.md#destroyarea) | 侧栏 | 销毁区域 | areaid: number 区域ID | bool: boolean 是否成功 |
| [GetAreaCenter](pages/apis/area.md#getareacenter) | 侧栏 | 获取区域中间点 | areaid: number 区域ID | pos: table 区域中心位置 |
| [GetAreaRectLength](pages/apis/area.md#getarearectlength) | 侧栏 | 获取区域各边长 | areaid: number 区域ID | lenx: number x轴向长度<br>leny: number y轴向长度<br>lenz: number z轴向长度 |
| [GetAreaRectRange](pages/apis/area.md#getarearectrange) | 侧栏 | 获取区域范围 | areaid: number 区域ID | posBeg: table 区域起始坐标<br>posEnd: table 区域结束坐标<br>worldId: number 星球id |
| [GetRandomPos](pages/apis/area.md#getrandompos) | 侧栏 | 随机区域内位置 | areaid: number 区域ID | pos: table 随机坐标 |
| [ObjInArea](pages/apis/area.md#objinarea) | 侧栏 | 检测对象是否在区域内 | areaid: number 区域ID<br>objid: number 对象ID | bool: boolean 是否在区域内 |
| [BlockInArea](pages/apis/area.md#blockinarea) | 侧栏 | 检测区域内是否有某个方块 | areaid: number 区域ID<br>blockid: number / string 方块类型ID | bool: boolean 是否在区域内 |
| [PosInArea](pages/apis/area.md#posinarea) | 侧栏 | 位置是否在区域内 | areaid: number 区域唯一ID<br>pos: table 位置(x\|y\|z)<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否在区域内 |
| [GetAreaPlayers](pages/apis/area.md#getareaplayers) | 侧栏 | 获取区域中的所有玩家 | areaid: number 区域唯一ID | objids: table 玩家ID组 |
| [GetAreaCreatures](pages/apis/area.md#getareacreatures) | 侧栏 | 获取区域中的所有生物 | areaid: number 区域唯一ID | objids: table 生物ID组 |
| [ClearAllBlock](pages/apis/area.md#clearallblock) | 侧栏 | 清空区域内全部方块 | areaid: number 区域唯一ID<br>blockid: number / string 方块类型ID<br>num: number 最大清除数量<br>btriggerevent: boolean 是否触发事件(默认false) | bool: boolean 是否成功 |
| [CloneAreaBlock](pages/apis/area.md#cloneareablock) | 侧栏 | 复制区域内方块到另一个区域 | areaid: number 区域唯一ID<br>pos: table 目标起始位置 | bool: boolean 是否成功 |
| [ReplaceAreaBlock](pages/apis/area.md#replaceareablock) | 侧栏 | 替换方块类型为新的方块类型 | areaid: number 区域唯一ID<br>srcblockid: number / string 区域内的方块类型<br>destblockid: number / string 替换的方块类型<br>face: number 方块朝向<br>color: string / number 颜色 | bool: boolean 是否成功 |
| [GetAllObjsInAreaRange](pages/apis/area.md#getallobjsinarearange) | 侧栏 | 获取区域范围内全部对象 | posbeg: table 起始位置<br>posend: table 末点位置<br>objtype: number 对象类型(ObjType) ObjType<br>worldId: number 星球id(默认当前主机所在星球) | objids: table 对象ID组 |
| [GetAllPlayersInAreaRange](pages/apis/area.md#getallplayersinarearange) | 侧栏 | 获取区域范围内全部玩家 | posbeg: table 起始位置<br>posend: table 末点位置<br>worldId: number 星球id(默认当前主机所在星球) | objids: table 对象ID组 |
| [GetAllCreaturesInAreaRange](pages/apis/area.md#getallcreaturesinarearange) | 侧栏 | 获取区域范围内全部生物 | posbeg: table 起始位置<br>posend: table 末点位置<br>worldId: number 星球id(默认当前主机所在星球) | objids: table 对象ID组 |
| [FillBlockAreaRange](pages/apis/area.md#fillblockarearange) | 侧栏 | 用方块填充区域范围 | posbeg: table 起始位置<br>posend: table 末点位置<br>blockid: number / string 方块类型<br>face: number 朝向<br>color: string / number 颜色<br>switch: boolean 是否开启<br>filltype: number 填充类型(AreaFillType) AreaFillType<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [ClearAllBlockAreaRange](pages/apis/area.md#clearallblockarearange) | 侧栏 | 清空区域范围内方块 | posbeg: table 起始位置<br>posend: table 末点位置<br>blockid: number / string 方块类型<br>btriggerevent: boolean 是否触发事件<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否成功 |
| [DestroyAllBlock](pages/apis/area.md#destroyallblock) | 侧栏 | 破坏区域内的方块 | areaid: number 区域ID<br>blockid: string / number 方块ID或资产ID<br>n: number 销毁数量(不填或者0则全部销毁)<br>candrop: boolean 是否掉落物品<br>btriggerevent: boolean 是否触发事件 | bool: boolean 操作是否成功 |
| [CloneAreaRange](pages/apis/area.md#clonearearange) | 侧栏 | 复制区域范围内方块到另一个区域 | posbeg: table 起始位置<br>posend: table 末点位置<br>deststartpos: table 目标起始位置<br>itype: number 操作类型<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 操作是否成功 |
| [ReplaceAreaRangeBlock](pages/apis/area.md#replacearearangeblock) | 侧栏 | 替换区域范围方块 | posbeg: table 起始位置<br>posend: table 末点位置<br>srcblockid: number / string 方块类型<br>destblockid: number / string 目标方块类型<br>face: number 朝向<br>inair: boolean 是否包括空气方块<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 操作是否成功 |
| [GetRandomAirPos](pages/apis/area.md#getrandomairpos) | 侧栏 | 获取一个区域内随机空气方块 | posbeg: table 区域起始位置<br>posend: table 区域结束位置<br>worldId: number 星球id(默认当前主机所在星球) | pos: table 随机空气位置(x,y,z) |
| [GetAreaBlockTypes](pages/apis/area.md#getareablocktypes) | 侧栏 | 获取区域内的方块类型 | areaid: number 区域ID | ids: table 方块类型ID组 |
| [GetBlockNum](pages/apis/area.md#getblocknum) | 侧栏 | 获取区域内的方块数量 | areaid: number 区域ID<br>blockid: string / number 方块ID | num: number 方块数量 |
| [CheckRangeCanPlace](pages/apis/area.md#checkrangecanplace) | 侧栏 | 检查指定范围内是否可以放置方块 | posbeg: table 区域起始位置<br>posend: table 区域结束位置<br>blockid: string / number 方块ID<br>worldId: number 星球id(默认当前主机所在星球) | bool: boolean 是否可以放置方块 |
| [GetRelativeActors](pages/apis/area.md#getrelativeactors) | 侧栏 | 获取区域中指定玩家关系的角色 | posbeg: table 区域起始位置<br>posend: table 区域结束位置<br>uin: number 玩家ID<br>relativing: number 关系类型(RelativeCampType) RelativeCampType<br>actortype: number 角色(ObjType) ObjType<br>worldId: number 星球id(默认当前主机所在星球) | num: number 数量<br>ids: table ID数组 |

<a id="apis-worldcontainer-worldcontainer"></a>

## WorldContainer — 容器模块管理接口 WorldContainer

来源：[容器模块管理接口 WorldContainer](pages/apis/worldcontainer.md#checkstorage)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [CheckStorage](pages/apis/worldcontainer.md#checkstorage) | 侧栏 | 检测储物箱 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret:boolean,resIdOrBlockId:number\|nil:是否为储物箱及方块标识（否仅返回false） |
| [ClearStorageBox](pages/apis/worldcontainer.md#clearstoragebox) | 侧栏 | 清空储物箱 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否清空成功 |
| [CheckStorageEmptyGrid](pages/apis/worldcontainer.md#checkstorageemptygrid) | 侧栏 | 检测储物箱空位 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>itemid: number / string 道具类型ID或资源ID<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否有可用格子 |
| [SetStorageItem](pages/apis/worldcontainer.md#setstorageitem) | 侧栏 | 设置储物箱格子道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>offset: number 格子索引(从1开始)<br>itemid: number / string 道具类型ID或资源ID<br>num: number 数量<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否设置成功 |
| [GetStorageItem](pages/apis/worldcontainer.md#getstorageitem) | 侧栏 | 获取储物箱格子道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>offset: number 格子索引(从1开始)<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret:itemid:number\|string\|nil,num:number\|nil:道具ID与数量（失败返回nil） |
| [AddStorageItem](pages/apis/worldcontainer.md#addstorageitem) | 侧栏 | 储物箱添加道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>itemid: number / string 道具类型ID或资源ID<br>num: number 数量<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / boolean / nil 实际添加数量（锁定商品返回false，失败返回nil） |
| [RemoveStorageItemByID](pages/apis/worldcontainer.md#removestorageitembyid) | 侧栏 | 储物箱按类型移除道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>itemid: number / string 道具类型ID或资源ID<br>num: number / nil 移除数量<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否执行成功 |
| [RemoveStorageItemByIndex](pages/apis/worldcontainer.md#removestorageitembyindex) | 侧栏 | 储物箱按格子移除道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>offset: number 格子索引(从1开始)<br>num: number / nil 移除数量<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否移除成功 |
| [AddItemToContainer](pages/apis/worldcontainer.md#additemtocontainer) | 侧栏 | 储物箱添加道具(大箱) | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>itemid: number / string 道具类型ID或资源ID<br>num: number 数量<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / boolean 实际添加数量（失败返回false） |
| [RemoveContainerItemByID](pages/apis/worldcontainer.md#removecontaineritembyid) | 侧栏 | 移除储物箱中一定数量道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>itemid: number / string 道具类型ID或资源ID<br>num: number 数量<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否移除成功 |
| [ClearContainer](pages/apis/worldcontainer.md#clearcontainer) | 侧栏 | 清空容器 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否清空成功 |
| [AddWorldStorageItems](pages/apis/worldcontainer.md#addworldstorageitems) | 侧栏 | 批量添加储物箱道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>itemids: table 道具列表({itemId,itemNum}...)<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number 累计成功添加数量 |
| [GetStorageItemInstanceId](pages/apis/worldcontainer.md#getstorageiteminstanceid) | 侧栏 | 获取储物箱道具实例ID | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>offset: number 格子索引(从1开始)<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: string / nil 实例ID（无则返回nil） |
| [GetAllStorageItemInstanceIds](pages/apis/worldcontainer.md#getallstorageiteminstanceids) | 侧栏 | 获取储物箱全部道具实例ID | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: table / nil 实例ID字符串数组（失败返回nil） |
| [SwapContainerItem](pages/apis/worldcontainer.md#swapcontaineritem) | 侧栏 | 交换容器与背包道具 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>grid: number 容器格子索引(从1开始，熔炉为约定槽位)<br>uin: number 玩家objid<br>grid2: number 背包格子索引(从1开始) | ret: boolean / nil 是否成功（坐标无方块等可能返回nil） |
| [GetGridAttr](pages/apis/worldcontainer.md#getgridattr) | 侧栏 | 获取格子属性 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>gridid:number:格子ID,attr:number:属性枚举(GridAttr)<br>worldId: number 星球id(默认当前主机所在星球) | ret: number 属性值 |

<a id="apis-mod-mod"></a>

## Mod — 资源模块管理接口 Mod

来源：[资源模块管理接口 Mod](pages/apis/mod.md#getcfgidbyassetid)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [GetCfgIdByAssetId](pages/apis/mod.md#getcfgidbyassetid) | 侧栏 | 通过资源id获取defid | assetId: string 资源id | cfgId: number defid |

<a id="apis-timer-timer"></a>

## Timer — 计时器模块管理接口 Timer

来源：[计时器模块管理接口 Timer](pages/apis/timer.md#isexist)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [IsExist](pages/apis/timer.md#isexist) | 侧栏 | 计时器是否存在 | id: number 计时器ID | ret: boolean 是否存在 |
| [CreateTimer](pages/apis/timer.md#createtimer) | 侧栏 | 创建计时器 | name: string 计时器名称 | timerid: number / nil 计时器ID |
| [DeleteTimer](pages/apis/timer.md#deletetimer) | 侧栏 | 删除计时器 | id: number 计时器ID | ret: boolean 是否成功 |
| [StartBackwardTimer](pages/apis/timer.md#startbackwardtimer) | 侧栏 | 开始倒计时 | id: number 计时器ID<br>interval: number 起始秒数<br>repeated:bool / nil 是否循环 | ret: boolean 是否成功 |
| [StartForwardTimer](pages/apis/timer.md#startforwardtimer) | 侧栏 | 开始正向计时 | id: number 计时器ID | ret: boolean 是否成功 |
| [PauseTimer](pages/apis/timer.md#pausetimer) | 侧栏 | 暂停计时器 | id: number 计时器ID | ret: boolean 是否成功 |
| [ResumeTimer](pages/apis/timer.md#resumetimer) | 侧栏 | 恢复计时器 | id: number 计时器ID | ret: boolean 是否成功 |
| [StopTimer](pages/apis/timer.md#stoptimer) | 侧栏 | 停止计时器 | id: number 计时器ID | ret: boolean 是否成功 |
| [ChangeTimerTime](pages/apis/timer.md#changetimertime) | 侧栏 | 设置计时器时间 | id: number 计时器ID<br>curtime: number 当前秒数 | ret: boolean 是否成功 |
| [GetTimerTime](pages/apis/timer.md#gettimertime) | 侧栏 | 获取计时器时间 | id: number 计时器ID | runtime: number / nil 当前秒数 |
| [ShowTimerWnd](pages/apis/timer.md#showtimerwnd) | 侧栏 | 显示计时器窗口 | playerids: number / table 玩家Uin或Uin数组<br>timerid: number 计时器ID<br>title: string / nil 标题 | ret: boolean 是否成功 |
| [HideTimerWnd](pages/apis/timer.md#hidetimerwnd) | 侧栏 | 隐藏计时器窗口 | playerids: number / table 玩家Uin或Uin数组 | ret: boolean 是否成功 |

<a id="apis-buff-buff"></a>

## Buff — 状态模块管理接口 Buff

来源：[状态模块管理接口 Buff](pages/apis/buff.md#addbuff)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [AddBuff](pages/apis/buff.md#addbuff) | 侧栏 | 附加效果 | objid: number 对象ID<br>buffid: number / string 效果ID<br>customticks: number 效果持续时间(-1表示默认配置，0表示无限) | bool: boolean 是否成功 |
| [RemoveBuff](pages/apis/buff.md#removebuff) | 侧栏 | 移除效果 | objid: number 对象ID<br>buffid: number / string 效果ID | bool: boolean 是否成功 |
| [ClearAllBuff](pages/apis/buff.md#clearallbuff) | 侧栏 | 清除所有效果 | objid: number 对象ID | bool: boolean 是否成功 |
| [ClearAllBadBuff](pages/apis/buff.md#clearallbadbuff) | 侧栏 | 清除所有负面效果 | objid: number 对象ID | bool: boolean 是否成功 |
| [ClearAllGoodBuff](pages/apis/buff.md#clearallgoodbuff) | 侧栏 | 清除所有有益效果 | objid: number 对象ID | bool: boolean 是否成功 |
| [HasBuff](pages/apis/buff.md#hasbuff) | 侧栏 | 判断是否有效果 | objid: number 对象ID<br>buffid: number / string 效果ID | bool: boolean 是否有该效果 |
| [GetBuffList](pages/apis/buff.md#getbufflist) | 侧栏 | 获取效果列表 | objid: number 对象ID | num: number 效果数量<br>ids: table 效果ID数组 |
| [GetBuffNumByBuffid](pages/apis/buff.md#getbuffnumbybuffid) | 侧栏 | 获取效果数量 | objid: number 对象ID<br>buffid: number / string 效果ID | num: number 效果数量 |
| [GetBuffLeftTime](pages/apis/buff.md#getbufflefttime) | 侧栏 | 获取效果剩余时间 | objid: number 对象ID<br>buffid: number / string 效果ID | num: number 剩余时间(秒，0表示永久) |
| [GetBuffDefName](pages/apis/buff.md#getbuffdefname) | 侧栏 | 获取效果名称 | buffid: number / string 效果ID | name: string 效果名称 |
| [GetBuffDefDesc](pages/apis/buff.md#getbuffdefdesc) | 侧栏 | 获取效果描述 | buffid: number / string 效果ID | value: string 状态效果描述 |
| [ReplaceBuff](pages/apis/buff.md#replacebuff) | 侧栏 | 替换效果 | objid: number 对象ID<br>buffsrc: number / string 源状态ID<br>buffdst: number / string 目标状态ID<br>customticks: number 持续时间(默认-1) | bool: boolean 是否成功 |

<a id="apis-chat-chat"></a>

## Chat — 消息模块管理接口 Chat

来源：[消息模块管理接口 Chat](pages/apis/chat.md#sendsystemmsg)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SendSystemMsg](pages/apis/chat.md#sendsystemmsg) | 侧栏 | 发送系统消息 | content: string 消息<br>playerID: number 玩家ID 0表示发给所有玩家 | ret: boolean 成功(true) |

<a id="apis-data-data"></a>

## Data — 普通变量数据管理接口 Data

来源：[普通变量数据管理接口 Data](pages/apis/data.md#setvalue)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetValue](pages/apis/data.md#setvalue) | 侧栏 | 设置变量值 | varId: string 变量ID<br>playerId: number 玩家ID(全局变量传nil)<br>value:any设置的值 | bool: boolean 是否设置成功 |
| [GetValue](pages/apis/data.md#getvalue) | 侧栏 | 获取变量值 | varId: string 变量ID<br>playerId: number 玩家ID(全局变量传nil) | value:any变量值；失败或无值返回nil |
| [IncreasesValue](pages/apis/data.md#increasesvalue) | 侧栏 | 数值变量增加值 | varId: string 变量ID<br>playerId: number 玩家ID(全局变量传nil)<br>value: number 增加的量 | num: number 增加后的值；参数错误返回nil |

<a id="apis-array-array"></a>

## Array — 数组变量数据管理接口 Array

来源：[数组变量数据管理接口 Array](pages/apis/array.md#setvalue)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetValue](pages/apis/array.md#setvalue) | 侧栏 | 设置数组值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value:any具体值<br>index: number 索引 | bool: boolean 是否设置成功 |
| [InsertValue](pages/apis/array.md#insertvalue) | 侧栏 | 插入数组值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value:any具体值<br>index: number 索引(可选，为空则添加到末尾) | bool: boolean 是否插入成功 |
| [ReplaceValue](pages/apis/array.md#replacevalue) | 侧栏 | 替换数组值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value:any新值<br>oldValue:any旧值 | bool: boolean 是否替换成功 |
| [GetValue](pages/apis/array.md#getvalue) | 侧栏 | 获取数组值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>index: number 索引 | value:any数组值(失败返回nil) |
| [GetIndexByValue](pages/apis/array.md#getindexbyvalue) | 侧栏 | 获取值对应的索引位置 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value:any具体值 | num: number 索引位置(失败返回nil) |
| [RemoveByValue](pages/apis/array.md#removebyvalue) | 侧栏 | 删除数组值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value:any具体值 | bool: boolean 是否删除成功 |
| [Remove](pages/apis/array.md#remove) | 侧栏 | 删除数组值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>index: number 索引 | bool: boolean 是否删除成功 |
| [Clear](pages/apis/array.md#clear) | 侧栏 | 清空数组 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil) | bool: boolean 是否清空成功 |
| [Sort](pages/apis/array.md#sort) | 侧栏 | 数组排序 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>isUp: number 排序方式(SortType) SortType | bool: boolean 是否排序成功 |
| [GetSize](pages/apis/array.md#getsize) | 侧栏 | 获取数组长度 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil) | num: number 数组元素数量(失败返回0) |
| [GetAllValue](pages/apis/array.md#getallvalue) | 侧栏 | 获取数组所有数据 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil) | values: table 数组所有值(失败返回空表{}) |
| [GetMax](pages/apis/array.md#getmax) | 侧栏 | 获取数组最大值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil) | num: number 最大值(失败返回nil) |
| [GetMin](pages/apis/array.md#getmin) | 侧栏 | 获取数组最小值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil) | num: number 最小值(失败返回nil) |
| [RandomValue](pages/apis/array.md#randomvalue) | 侧栏 | 获取数组随机值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil) | value:any随机元素值(失败返回nil) |
| [HasValue](pages/apis/array.md#hasvalue) | 侧栏 | 数组是否有值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value:any具体值 | bool: boolean 是否包含该值 |
| [HasValueByNo](pages/apis/array.md#hasvaluebyno) | 侧栏 | 数组索引是否有值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>ix: number 索引 | bool: boolean 该索引位置是否有值 |
| [InsertValues](pages/apis/array.md#insertvalues) | 侧栏 | 数组合并插入 | varId1: string 目标数组ID<br>playerId1: number 目标数组玩家uin(全局数组传nil)<br>index: number 插入索引(可选，为空则添加到末尾)<br>varId2: string 源数组ID<br>playerId2: number 源数组玩家uin(全局数组传nil) | bool: boolean 是否插入成功 |
| [RemoveByValues](pages/apis/array.md#removebyvalues) | 侧栏 | 删除数组中相同值 | varId1: string 目标数组ID<br>playerId1: number 目标数组玩家uin(全局数组传nil)<br>varId2: string 源数组ID<br>playerId2: number 源数组玩家uin(全局数组传nil) | bool: boolean 是否删除成功 |
| [GetCountByValue](pages/apis/array.md#getcountbyvalue) | 侧栏 | 获取值出现次数 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value:any具体值 | num: number 值出现的次数(失败返回0) |
| [IncreasesValue](pages/apis/array.md#increasesvalue) | 侧栏 | 增加数组值 | varId: string 数组ID<br>playerId: number 玩家uin(全局数组传nil)<br>value: number 增加值<br>index: number 索引 | bool: boolean 是否增加成功 |

<a id="apis-table-table"></a>

## Table — 二维表变量数据管理接口 Table

来源：[二维表变量数据管理接口 Table](pages/apis/table.md#updateallvalue)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [UpdateAllValue](pages/apis/table.md#updateallvalue) | 侧栏 | 更新整张表 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>value: table 新表数据 | ret: boolean / nil 是否成功 |
| [Clear](pages/apis/table.md#clear) | 侧栏 | 清空表格 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil） | ret: boolean 是否成功 |
| [InsertValue](pages/apis/table.md#insertvalue) | 侧栏 | 在末尾插入一行数据 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>...:any列值依次传入（中间不可传 nil） | ret: boolean 是否成功 |
| [InsertValueByRow](pages/apis/table.md#insertvaluebyrow) | 侧栏 | 在指定行插入一行数据 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>value: table 列值<br>row: number / nil 插入位置（nil 表示插到末尾） | ret: boolean 是否成功 |
| [GetValue](pages/apis/table.md#getvalue) | 侧栏 | 获取表格数据 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>row: number 行号<br>col: number / string / nil 列号或列名（可省略） | value:any / nil 单元格值或整行表 |
| [GetAllValue](pages/apis/table.md#getallvalue) | 侧栏 | 获取整张表 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil） | value: table / nil 整张表数据 |
| [SetValue](pages/apis/table.md#setvalue) | 侧栏 | 设置单元格或整行数据 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>row: number / table 行号或行号数组<br>col: number / string / nil 列号或列名（可省略）<br>value:any新值或整行表 | ret: boolean / nil 是否成功 |
| [RemoveRow](pages/apis/table.md#removerow) | 侧栏 | 删除行 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>row: number / table 行号或行号列表 | ret: boolean 是否成功 |
| [GetValuesByCol](pages/apis/table.md#getvaluesbycol) | 侧栏 | 获取指定列的所有行数据 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>col: number / string 列号或列名 | ret: table / nil 该列所有行数据 |
| [GetRows](pages/apis/table.md#getrows) | 侧栏 | 获取行数 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil） | ret: number / nil 行数 |
| [GetCols](pages/apis/table.md#getcols) | 侧栏 | 获取列数 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil） | ret: number / nil 列数 |
| [GetColIndex](pages/apis/table.md#getcolindex) | 侧栏 | 获取列索引 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>key:any列名或列 key | ret: number / nil 列索引 |
| [GetRowIndex](pages/apis/table.md#getrowindex) | 侧栏 | 查找行号 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>col: number / string 列号或列名<br>value:any要匹配的值<br>cmp:function / nil 比较函数(可为nil，function(a,value) return a == value end)，默认判断值相等 ction | ret: number / nil 行号 |
| [GetRowIndexs](pages/apis/table.md#getrowindexs) | 侧栏 | 查找全部行号 | varId: string 表ID<br>playerId: number / nil 玩家Uin（全局表传nil）<br>col: number / string 列号或列名<br>value:any要匹配的值<br>cmp:function / nil 比较函数(可为nil，function(a,value) return a == value end)，默认判断值相等 ction | ret: table / nil 行号列表 |
| [GetTableColKeys](pages/apis/table.md#gettablecolkeys) | 侧栏 | 获取列名列表 | varId: string 表ID | ret: table / nil 列名列表，失败为 nil |

<a id="apis-map-map"></a>

## Map — 一维表变量数据管理接口 Map

来源：[一维表变量数据管理接口 Map](pages/apis/map.md#setvalueandcallback)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetValueAndCallBack](pages/apis/map.md#setvalueandcallback) | 侧栏 | 回调设置KV数据 | varId: string 变量表或排行榜ID<br>playerId: number 玩家Uin<br>key: string / number 键（数字会转字符串）<br>value: string / number / boolean 值<br>callback:function完成回调 | ret:bool是否成功发起调用 |
| [SetValueAndBlock](pages/apis/map.md#setvalueandblock) | 侧栏 | 阻塞设置KV数据 | varId: string / userdata 变量表或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键<br>value: string / number / boolean 值 | ret:bool是否已投递处理 |
| [RemoveValueAndCallBack](pages/apis/map.md#removevalueandcallback) | 侧栏 | 回调删除KV数据 | varId: string / userdata 变量表或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键<br>callback:function完成回调 | ret:bool是否成功发起调用 |
| [RemoveValueAndBlock](pages/apis/map.md#removevalueandblock) | 侧栏 | 阻塞删除KV数据 | varId: string / userdata 变量表或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键 | ret:bool是否已投递处理 |
| [UpdateValueAndCallback](pages/apis/map.md#updatevalueandcallback) | 侧栏 | 回调更新KV数据 | varId: string 变量表ID<br>playerId: number 玩家Uin<br>key: string / number 键<br>callback:function完成回调 | ret:bool是否成功发起调用 |
| [GetValueAndCallBack](pages/apis/map.md#getvalueandcallback) | 侧栏 | 回调获取KV数据 | varId: string / userdata 变量表或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键<br>callback:function完成回调 | ret:bool是否成功发起调用 |
| [GetValueAndBlock](pages/apis/map.md#getvalueandblock) | 侧栏 | 阻塞获取KV数据 | varId: string / userdata 变量表或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键 | ret:bool是否已投递处理 |
| [GetIndexValueAndCallback](pages/apis/map.md#getindexvalueandcallback) | 侧栏 | 回调获取排行榜指定名次 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>index: number 名次索引<br>ascending:bool是否升序<br>callback:function完成回调 | ret:bool是否成功发起调用 |
| [GetIndexValueAndBlock](pages/apis/map.md#getindexvalueandblock) | 侧栏 | 阻塞获取排行榜指定名次 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>index: number 名次索引<br>ascending:bool是否升序 | ret:bool是否已投递处理 |
| [GetNumValuesAndCallback](pages/apis/map.md#getnumvaluesandcallback) | 侧栏 | 回调获取排行榜前N条 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>num: number 条数<br>ascending:bool是否升序<br>callback:function完成回调 | ret:bool是否成功发起调用 |
| [GetRangeValuesAndCallback](pages/apis/map.md#getrangevaluesandcallback) | 侧栏 | 回调获取排行榜分数区间 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>min: number 最小分数<br>max: number 最大分数<br>ascending:bool是否升序<br>pagesize: number 单页条数<br>callback:function完成回调 | ret:bool是否成功发起调用 |
| [SetRankValueAndBlock](pages/apis/map.md#setrankvalueandblock) | 侧栏 | 阻塞设置排行榜分数 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键<br>value: number 分数<br>extendvalue: string / number / boolean / nil 扩展信息（仅更新不删，删请用Remove接口） | ret:bool是否已投递处理 |
| [ClearData](pages/apis/map.md#cleardata) | 侧栏 | 清空表数据 | varId: string / userdata 变量表或临时Map<br>playerId: number 玩家Uin | ret:bool / nil 是否成功 |
| [IncreasesRankValueAndBlock](pages/apis/map.md#increasesrankvalueandblock) | 侧栏 | 阻塞增加排行榜分数 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键<br>value: number 增量<br>extendvalue: string / number / boolean / nil 扩展信息 | ret:bool是否已投递处理 |
| [IncreasesRankValueAndCallback](pages/apis/map.md#increasesrankvalueandcallback) | 侧栏 | 回调增加排行榜分数 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>key: string / number 键<br>value: number 增量<br>extendvalue: string / number / boolean / nil 扩展信息<br>call_back:function完成回调 | ret:bool是否已投递处理 |
| [GetRangeIndexsAndCallback](pages/apis/map.md#getrangeindexsandcallback) | 侧栏 | 回调获取排行榜名次区间 | varId: string / userdata 排行榜变量或临时Map<br>playerId: number 玩家Uin<br>min: number 最前名次<br>max: number 最后名次<br>ascending:bool是否升序<br>callback:function完成回调 | ret:bool是否成功发起调用 |

<a id="apis-world-world"></a>

## World — 世界模块管理接口 World

来源：[世界模块管理接口 World](pages/apis/world.md#stopparticleonpos)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [StopParticleOnPos](pages/apis/world.md#stopparticleonpos) | 侧栏 | 停止指定位置的粒子特效 | x: number 坐标x(传入创建+偏移后的位置X)<br>y: number 坐标y(传入创建+偏移后的位置X)<br>z: number 坐标z(传入创建+偏移后的位置X)<br>particleId: number / string 特效ID或路径<br>worldId: number / nil 星球ID | ret: boolean 是否成功 |
| [SetParticleTransform](pages/apis/world.md#setparticletransform) | 侧栏 | 设置粒子变换 | pos: table 位置坐标（传入创建+偏移后的位置）<br>particleIdArg: number / string / table 特效ID/路径或数组<br>offset: table / nil 偏移（米）<br>rot: table / nil 旋转<br>scale: table / nil 缩放<br>worldId: number / nil 星球ID | ret: boolean 是否成功 |
| [PlayParticle](pages/apis/world.md#playparticle) | 侧栏 | 播放粒子特效 | pos: table 位置（传入创建+偏移后的位置）<br>particleIdArg: number / string / table 特效ID/路径或数组<br>ptimeArg: number / nil 持续秒数<br>offset: table / nil 偏移（米）<br>rot: table / nil 旋转<br>scale: table / nil 缩放<br>worldId: number / nil 星球ID | ret: boolean 是否成功 |
| [GetLightByPos](pages/apis/world.md#getlightbypos) | 侧栏 | 获取光照强度 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>worldId: number / nil 星球ID | lv: number 光照强度(0~16)，失败为-1 |
| [SpawnCreature](pages/apis/world.md#spawncreature) | 侧栏 | 生成生物 | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z<br>mobid: number / string 生物类型<br>num: number / nil 数量<br>trigger:bool / nil 是否触发事件<br>worldId: number / nil 星球ID | objs: table / nil 生成的生物ID数组 |
| [DespawnActor](pages/apis/world.md#despawnactor) | 侧栏 | 移除生物 | objid: number 对象objID | ret: boolean 是否成功 |
| [GetPlayerTotal](pages/apis/world.md#getplayertotal) | 侧栏 | 获取玩家数量 | alive: number / nil 玩家状态（0阵亡 1存活 -1全部） | ret: number 玩家数量，失败为-1 |
| [GetAllPlayers](pages/apis/world.md#getallplayers) | 侧栏 | 获取全部玩家对象ID列表 | alive: number / nil 玩家状态（0阵亡 1存活 -1全部） | list: table / nil 玩家objid数组 |
| [GetSpawnPoint](pages/apis/world.md#getspawnpoint) | 侧栏 | 获取世界默认出生点 | worldId: number / nil 星球ID（nil或-1表示当前星球） | x: number 坐标x<br>y: number 坐标y<br>z: number 坐标z |
| [FindCanSpawnMobPosList](pages/apis/world.md#findcanspawnmobposlist) | 侧栏 | 查找附近可刷怪位置列表 | centerX: number 中心x<br>centerY: number 中心y<br>centerZ: number 中心z<br>radius: number 半径<br>includeCenterPos:bool / nil 是否包含中心点<br>worldId: number / nil 星球ID(默认当前主机所在星球) | posList: table / nil 位置列表 |
| [FindNearestPlayerByPos](pages/apis/world.md#findnearestplayerbypos) | 侧栏 | 获取离指定位置最近的玩家 | posX: number x<br>posY: number y<br>posZ: number z<br>worldId: number / nil 星球ID(默认当前主机星球) | objid: number / nil 玩家ID |
| [PlaySoundEffectOnPos](pages/apis/world.md#playsoundeffectonpos) | 侧栏 | 播放音效 | pos: table 位置<br>soundId: number 音效ID<br>volume: number 音量(0~100)<br>pitch: number / nil 音调<br>isLoop:bool是否循环<br>worldId: number / nil 星球ID | ret: boolean 是否成功 |
| [StopSoundEffectOnPos](pages/apis/world.md#stopsoundeffectonpos) | 侧栏 | 停止指定位置上的音效 | pos: table 位置<br>soundId: number 音效ID（-1表示全部）<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否成功 |
| [PauseSoundEffectOnPos](pages/apis/world.md#pausesoundeffectonpos) | 侧栏 | 暂停/恢复音效 | pos: table 位置<br>soundId: number 音效ID（-1表示全部）<br>pause: boolean true暂停 false恢复<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否成功 |
| [IsDaytime](pages/apis/world.md#isdaytime) | 侧栏 | 是否白天 | 无 | ret: boolean 是否白天 |
| [SetHours](pages/apis/world.md#sethours) | 侧栏 | 设置时间（小时） | time: number 小时（0~24） | ret: boolean 是否成功 |
| [GetHours](pages/apis/world.md#gethours) | 侧栏 | 获取时间（小时） | 无 | curHour: number / nil 小时 |
| [GetDay](pages/apis/world.md#getday) | 侧栏 | 获取天数 | 无 | ret: number / nil 天数 |
| [SetGravity](pages/apis/world.md#setgravity) | 侧栏 | 设置重力 | value: number 重力值 | ret: boolean 是否成功 |
| [AddGravity](pages/apis/world.md#addgravity) | 侧栏 | 增加重力 | value: number 增加量 | ret: boolean 是否成功 |
| [GetGravity](pages/apis/world.md#getgravity) | 侧栏 | 获取重力 | worldId: number / nil 星球ID(默认当前主机所在星球) | value: number / nil 重力值 |
| [IsChunkLoaded](pages/apis/world.md#ischunkloaded) | 侧栏 | 区块是否加载 | x: number x坐标<br>z: number z坐标<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否已加载 |
| [CanMobSpawnOnPosXZ](pages/apis/world.md#canmobspawnonposxz) | 侧栏 | 获取可刷怪的Y坐标 | x: number x<br>y: number y<br>z: number z<br>worldId: number / nil 星球ID(默认当前主机所在星球) | posy: number 查到的可刷怪落脚 Y（-1 表示未找到） |
| [GetHostWorldId](pages/apis/world.md#gethostworldid) | 侧栏 | 获取主机星球ID | 无 | worldId: number 星球ID |
| [SpawnProjectile](pages/apis/world.md#spawnprojectile) | 侧栏 | 生成投掷物 | objid: number / nil 发射者objid<br>itemid: number / string 道具ID或资源ID<br>x: number 起点x<br>y: number 起点y<br>z: number 起点z<br>dstx: number 目标x<br>dsty: number 目标y<br>dstz: number 目标z<br>speed: number / nil 速度<br>worldId: number / nil 星球ID(默认当前主机所在星球) | objid: number / nil 投掷物objid |
| [SpawnProjectileByDir](pages/apis/world.md#spawnprojectilebydir) | 侧栏 | 按方向生成投掷物 | objid: number 发射者objid<br>itemid: number / string 道具类型/资源ID<br>x\|y\|z: number 生成位置坐标<br>dirx\|diry\|dirz: number 飞行方向分量<br>speed: number 速度<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / nil 投掷物ID（失败返回nil） |
| [GetBiomeType](pages/apis/world.md#getbiometype) | 侧栏 | 获取地形类型 | posX\|posZ: number 位置坐标<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / nil 地形类型（BiomeType） |
| [GetBiomeGroup](pages/apis/world.md#getbiomegroup) | 侧栏 | 获取地形组类型 | posX\|posZ: number 位置坐标<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / nil 地形组类型（WeatherGroup） |
| [FindEcosystem](pages/apis/world.md#findecosystem) | 侧栏 | 查找地形位置 | x\|y\|z: number 查找起点位置坐标<br>biomeType: number 地形类型（BiomeType） BiomeType<br>radius: number / nil 查找半径<br>worldId: number / nil 星球ID(默认当前主机所在星球) | retX\|retY\|retZ: number / nil 找到的地形位置坐标（失败返回nil） |
| [PixelMapAddMarker](pages/apis/world.md#pixelmapaddmarker) | 侧栏 | 地图增加标记 | uin: number 玩家ID<br>id: string 标记ID<br>params: table 标记参数<br>worldid: number / nil 星球ID | ret: boolean 是否添加成功 |
| [PixelMapRefreshMarker](pages/apis/world.md#pixelmaprefreshmarker) | 侧栏 | 地图刷新标记 | uin: number 玩家ID<br>id: string 标记ID<br>params: table 标记参数(提供改变的参数即可)<br>worldid: number / nil 星球ID | ret: boolean 是否刷新成功 |
| [PixelMapDelMarker](pages/apis/world.md#pixelmapdelmarker) | 侧栏 | 地图删除标记 | uin: number 玩家ID<br>id: string 标记ID<br>worldid: number / nil 星球ID | ret: boolean 是否删除成功 |
| [PixelMapAddTexture](pages/apis/world.md#pixelmapaddtexture) | 侧栏 | 增加地图纹理标签 | uin: number 玩家ID<br>id: string 纹理ID<br>params: table 纹理参数<br>worldid: number / nil 星球ID | ret: boolean 是否添加成功 |
| [PixelMapRefreshTexture](pages/apis/world.md#pixelmaprefreshtexture) | 侧栏 | 刷新地图纹理标签 | uin: number 玩家ID<br>id: string 纹理ID<br>params: table 纹理参数(提供改变的参数即可)<br>worldid: number / nil 星球ID | ret: boolean 是否刷新成功 |
| [PixelMapDelTexture](pages/apis/world.md#pixelmapdeltexture) | 侧栏 | 地图删除纹理标签 | uin: number 玩家ID<br>id: string 纹理ID<br>worldid: number / nil 星球ID | ret: boolean 是否删除成功 |
| [SetSkyBoxColorAnim](pages/apis/world.md#setskyboxcoloranim) | 侧栏 | 设置天空盒颜色(动效) | playerid: number 玩家ID<br>itype: number 颜色属性枚举(SkyboxColor) SkyboxColor<br>color: string 16进制颜色值(如0xffffff)<br>animId: number 动画枚举(Easing) Easing<br>animTime: number 动画时间<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetTimeVanishingSpeed](pages/apis/world.md#settimevanishingspeed) | 侧栏 | 设置时间流逝速度 | speed: number 时间流逝速度 | ret: boolean 是否设置成功 |
| [SetSkyBoxTemplate](pages/apis/world.md#setskyboxtemplate) | 侧栏 | 设置天空盒模板 | value: number / string 模板值<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否设置成功 |
| [SetSkyBoxMaps](pages/apis/world.md#setskyboxmaps) | 侧栏 | 设置天空盒贴图 | itype: number 贴图类型(SkyboxMap) SkyboxMap<br>url: string 图片链接<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetSkyBoxColor](pages/apis/world.md#setskyboxcolor) | 侧栏 | 设置天空盒颜色 | time: number 游戏时间(小时)<br>itype: number 颜色属性枚举(SkyboxColor) SkyboxColor<br>color: string 16进制颜色值(如0xffffff)<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetSkyBoxAttr](pages/apis/world.md#setskyboxattr) | 侧栏 | 设置天空盒属性 | time: number 游戏时间(小时)<br>itype: number 参数类型(SkyboxAttr) SkyboxAttr<br>value: number 参数值(0~100)<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetSkyBoxAttrWithNoTime](pages/apis/world.md#setskyboxattrwithnotime) | 侧栏 | 设置天空盒属性(不带时间) | itype: number 参数类型(SkyboxAttrNoTime) SkyboxAttrNoTime<br>value: number 参数值(0~100)<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetSkyBoxFilter](pages/apis/world.md#setskyboxfilter) | 侧栏 | 设置天空盒滤镜 | playerid: number 玩家ID<br>itype: number 参数类型(SkyboxFilter) SkyboxFilter<br>value: number / string 参数值(0~100)或16进制颜色值(如0xffffff)<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetSkyBoxSwitch](pages/apis/world.md#setskyboxswitch) | 侧栏 | 设置天空盒开关 | time: number 游戏时间(小时)<br>itype: number 参数类型(SkyboxSwitch) SkyboxSwitch<br>value: number 开关值(0/1)<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetSkyBoxMapsAnim](pages/apis/world.md#setskyboxmapsanim) | 侧栏 | 设置天空盒贴图(动效) | playerid: number 玩家ID<br>itype: number 贴图类型(SkyboxMap) SkyboxMap<br>url: string 图片链接<br>animId: number 动画枚举(Easing) Easing<br>animTime: number 动画时间<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [SetSkyBoxFilterAnim](pages/apis/world.md#setskyboxfilteranim) | 侧栏 | 设置天空盒滤镜(动效) | playerid: number 玩家ID<br>itype: number 参数类型(SkyboxFilter) SkyboxFilter<br>value: number / string 参数值(0~100)或颜色值<br>animId: number 动画枚举(Easing) Easing<br>animTime: number 动画时间<br>worldId: number / nil 星球ID | ret: boolean 是否设置成功 |
| [GetLocalDate](pages/apis/world.md#getlocaldate) | 侧栏 | 获取本地时间字段 | enum: number 枚举值（EventDate） | ret: number 时间值 |
| [GetLocalDateString](pages/apis/world.md#getlocaldatestring) | 侧栏 | 获取本地时间字符串 | 无 | ret: string 时间字符串 |
| [GetServerDate](pages/apis/world.md#getserverdate) | 侧栏 | 获取服务器时间字段 | enum: number 枚举值（EventDate） | ret: number 时间值（取不到返回0） |
| [GetDateFromTime](pages/apis/world.md#getdatefromtime) | 侧栏 | 时间戳转时间字段 | time: number 时间戳<br>enum: number 枚举值（EventDate） EventDate | ret: number 时间值（入参非法返回0） |
| [GetDirRayDetection](pages/apis/world.md#getdirraydetection) | 侧栏 | 方向射线检测 | posbegin: table 起点{x=0,y=0,z=0}<br>dir: table 方向向量{x=0,y=0,z=0}<br>maxlen: number 最大检测距离<br>picktype: number 检测类型(RayDetectType) RayDetectType<br>worldId: number / nil 星球ID<br>ignoreObjs: table / nil 忽略对象ID数组<br>ignorePrefabs: table / nil 忽略方块/生物类型数组 | ret:number\|nil,vec:table\|nil:命中ID与命中位置{x=0,y=0,z=0}（未命中返回nil） |
| [GetRayLength](pages/apis/world.md#getraylength) | 侧栏 | 计算射线长度 | srcx\|srcy\|srcz: number 起点坐标<br>dstx\|dsty\|dstz: number 终点坐标<br>distance: number 最大检测距离<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / nil 射线长度（失败返回nil） |
| [GetRayBlock](pages/apis/world.md#getrayblock) | 侧栏 | 射线命中方块 | srcx\|srcy\|srcz: number 起点坐标<br>face: number 方向/面<br>distance: number 最大检测距离<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / string / nil 方块ID（可能返回自定义资源ID；未命中返回nil） |
| [CalcDirectionByYawDirection](pages/apis/world.md#calcdirectionbyyawdirection) | 侧栏 | 局部方向转世界方向(向量) | objid: number 对象ID<br>vx\|vy\|vz: number 局部方向分量 | ret:table\|nil:世界方向向量{x: number, y: number, z: number}（失败返回nil） |
| [CalcDirectionByYawAngle](pages/apis/world.md#calcdirectionbyyawangle) | 侧栏 | 局部方向转世界方向(角度) | objid: number 对象ID<br>yaw: number 水平角(度制)<br>pitch: number 俯仰角(度制) | ret: table / nil 世界方向向量{x,y,z}（失败返回nil） |
| [CalcDirectionByCoord](pages/apis/world.md#calcdirectionbycoord) | 侧栏 | 坐标转表 | x: number 坐标分量x<br>y: number 坐标分量y<br>z: number 坐标分量z | ret:table:方向向量{x: number, y: number, z: number} |
| [CalcDirectionByAngle](pages/apis/world.md#calcdirectionbyangle) | 侧栏 | 角度转方向向量 | yaw: number 水平角(度制)<br>pitch: number 俯仰角(度制) | ret:table\|nil:方向向量{x: number, y: number, z: number}（入参非法返回nil） |
| [RandomParticleEffectID](pages/apis/world.md#randomparticleeffectid) | 侧栏 | 随机特效ID | 无 | ret: number / nil 特效ID（取不到返回nil） |
| [RandomSoundID](pages/apis/world.md#randomsoundid) | 侧栏 | 随机音效ID | 无 | ret: number / nil 音效ID（取不到返回nil） |
| [CalcDistance](pages/apis/world.md#calcdistance) | 侧栏 | 计算两点距离 | posSrc:table:源坐标{x: number, y: number, z: number}<br>posDst:table:目标坐标{x: number, y: number, z: number} | ret: number / nil 两点距离（入参非法返回nil） |
| [SetGroupWeather](pages/apis/world.md#setgroupweather) | 侧栏 | 设置天气组天气 | groupid: number 天气组ID(WeatherGroup) WeatherGroup<br>weatherid: number 天气ID(GroupWeatherType) GroupWeatherType<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否设置成功 |
| [RandomWeatherID](pages/apis/world.md#randomweatherid) | 侧栏 | 随机天气ID | 无 | ret: number / nil 天气ID（取不到返回nil） |
| [GetGroupWeather](pages/apis/world.md#getgroupweather) | 侧栏 | 获取天气组天气 | groupid: number 天气组ID(WeatherGroup) WeatherGroup<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: number / nil 天气值（入参非法返回nil） |
| [SetSpawnPoint](pages/apis/world.md#setspawnpoint) | 侧栏 | 设置出生点 | x\|y\|z: number 方块坐标 | ret: boolean 是否设置成功 |
| [CalcDirectionByPos2Pos](pages/apis/world.md#calcdirectionbypos2pos) | 侧栏 | 两点单位方向 | pos1: table 位置1{x=number,y=number,z=number}<br>pos2: table 位置2{x=number,y=number,z=number} | ret: table / nil 单位方向{x,y,z}（入参非法返回nil） |
| [SetWorldCreateMobRule](pages/apis/world.md#setworldcreatemobrule) | 侧栏 | 设置世界生物生成规则 | cfgs: table 生物规则配置<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否设置成功 |
| [GetWorldCreateMobRule](pages/apis/world.md#getworldcreatemobrule) | 侧栏 | 获取生物生成密度 | biometype: number 地形类型(BiomeType), biometype < 0 返回全部, biometype > 0 返回指定地形 BiomeType<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: table / nil biometype < 0 时返回 {[biomeId]={{id, weight}}}, biometype > 0 时返回 {{id, weight}} |
| [SetMobSpawnDensity](pages/apis/world.md#setmobspawndensity) | 侧栏 | 该方法的主要作用： | mobType:number<br>density:number<br>worldId:number\|nil | ret:boolean |
| [SetPlantGrowRate](pages/apis/world.md#setplantgrowrate) | 侧栏 | 设置农作物生长倍率 | rate: number 时间倍率(>0)<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否设置成功 |
| [SetInnerViewEnable](pages/apis/world.md#setinnerviewenable) | 侧栏 | 设置内置界面启用 | iview: number 弹窗类型枚举(InnerPopUpview) InnerPopUpview<br>bopen: boolean 启用(true)/禁用(false) | ret: boolean 是否设置成功 |
| [SetMidJoin](pages/apis/world.md#setmidjoin) | 侧栏 | 设置中途加入开关 | enable: boolean 是否允许中途加入 | ret: boolean 是否设置成功 |
| [GetGameMode](pages/apis/world.md#getgamemode) | 侧栏 | 获取游戏模式 | 无 | ret: number / nil 游戏模式(WorldType) |
| [SetLightByPos](pages/apis/world.md#setlightbypos) | 侧栏 | 设置方块光照 | x: number 位置x<br>y: number 位置y<br>z: number 位置z<br>value: number 光照强度(0~15)<br>worldId: number / nil 星球ID(默认当前主机所在星球) | ret: boolean 是否设置成功 |

<a id="apis-item-item"></a>

## Item — 道具模块管理接口 Item

来源：[道具模块管理接口 Item](pages/apis/item.md#getitemname)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [GetItemName](pages/apis/item.md#getitemname) | 侧栏 | 获取道具名称 | itemid: number / string 道具ID | name: string 道具名称 |
| [RandomItemID](pages/apis/item.md#randomitemid) | 侧栏 | 随机获取道具ID | 无 | num: number 道具ID |
| [RandomProjectileID](pages/apis/item.md#randomprojectileid) | 侧栏 | 随机获取投掷物ID | 无 | num: number 道具ID |
| [GetAttr](pages/apis/item.md#getattr) | 侧栏 | 获取道具属性 | itemid: number / string 道具ID<br>attr: number 属性类型枚举(ItemAttr) ItemAttr | num: number 属性值 |
| [GetItemDesc](pages/apis/item.md#getitemdesc) | 侧栏 | 获取道具描述 | itemid: number / string 道具ID | name: string 道具描述 |
| [GetCustomGunAttr](pages/apis/item.md#getcustomgunattr) | 侧栏 | 获取自定义枪械属性 | itemid: number / string 道具ID<br>attrname: string 属性名(GunAttr) GunAttr | obj:any属性值 |
| [GetCraftIDNum](pages/apis/item.md#getcraftidnum) | 侧栏 | 获取道具配方数量 | itemid: number / string 道具ID | num: number 配方数量 |
| [GetCraftMaterialAndNum](pages/apis/item.md#getcraftmaterialandnum) | 侧栏 | 获取道具配方材料与数量 | itemid:number\|string:道具ID,index:number:索引ID(从1开始) | obj: table 原料信息{{itemid<br>num}} |
| [GetCraftDef](pages/apis/item.md#getcraftdef) | 侧栏 | 根据ID获取配方 | idCraft: number / string 配方ID | obj: table 部分配方信息（合成物ID、合成物数量、原料、工匠台ID、类型） |
| [GetFacade](pages/apis/item.md#getfacade) | 侧栏 | 获取道具类型外观 | itemid: number / string 道具类型ID或道具预制ID | name: string 道具类型外观 |
| [CreateItemInstInWorld](pages/apis/item.md#createiteminstinworld) | 侧栏 | 在位置上创建道具掉落物 | itemid: number / string 道具ID<br>pos: table 掉落物位置{x,y,z}<br>worldId: number 星球ID(默认当前主机所在星球) | id: number / nil 对象ID |
| [CreateGunInWorld](pages/apis/item.md#createguninworld) | 侧栏 | 在位置上创建枪械掉落物 | itemid: number / string 道具ID<br>pos: table 掉落物位置{x,y,z}<br>worldId: number 星球ID(默认当前主机所在星球) | id: number / nil 对象ID |
| [GetEquipItemGridID](pages/apis/item.md#getequipitemgridid) | 侧栏 | 获取装备道具装备栏网格id | itemid: number / string 装备道具ID | num: number 装备栏位置 BackpackBeginIndex.Equip + (EquipSlotType) |
| [ModifyGunAttribute](pages/apis/item.md#modifygunattribute) | 侧栏 | 修改枪械道具实例的属性 | instId: string 道具实例id<br>key: string 属性的枚举(GunAttr) GunAttr<br>value: number / string / bool 值 | bool: boolean 是否成功 |
| [GetGunAttribute](pages/apis/item.md#getgunattribute) | 侧栏 | 获取枪械道具实例的属性 | instId: string 道具实例id<br>key: string 属性的枚举(GunAttr) GunAttr | value: number / string / bool / nil 值 |
| [GetGunPrefabAttribute](pages/apis/item.md#getgunprefabattribute) | 侧栏 | 获取枪预制的属性 | instId: string 道具实例id<br>key: string 属性的枚举(GunAttr) GunAttr | value: number / string / bool / nil 值 |
| [GetItemIdByInstanceId](pages/apis/item.md#getitemidbyinstanceid) | 侧栏 | 根据道具实例ID获取道具ID | instId: string 道具实例id | itemId: number / string / nil 道具id |
| [AddSubModelPart](pages/apis/item.md#addsubmodelpart) | 侧栏 | 给道具实例添加一个模型子部件 | instId: string 道具实例id<br>partName: string 子部件名字<br>boneName: string 挂点<br>modelStr: string 模型<br>offset: table 位置偏移<br>rot: table 旋转<br>scale: table 缩放 | partName: string / nil 部件名字 |
| [DeleteSubModelPart](pages/apis/item.md#deletesubmodelpart) | 侧栏 | 删除一个道具实例的模型子部件 | instId: string 道具实例id<br>partName: string 子部件名字 | bool: boolean 是否成功 |
| [ReplaceSubModelPart](pages/apis/item.md#replacesubmodelpart) | 侧栏 | 修改一个道具实例的模型子部件 | instId: string 道具实例id<br>partName: string 子部件名字<br>boneName: string 挂点<br>modelStr: string 模型<br>offset: table 位置偏移<br>rot: table 旋转<br>scale: table 缩放 | bool: boolean 是否成功 |
| [SetStringCustomData](pages/apis/item.md#setstringcustomdata) | 侧栏 | 设置道具实例的自定义数据string | instId: string 道具实例id<br>key: string 键<br>value: string 值 | bool: boolean 是否成功 |
| [SetBoolCustomData](pages/apis/item.md#setboolcustomdata) | 侧栏 | 设置道具实例的自定义数据bool | instId: string 道具实例id<br>key: string 键<br>value:bool值 | bool: boolean 是否成功 |
| [SetNumberCustomData](pages/apis/item.md#setnumbercustomdata) | 侧栏 | 设置道具实例的自定义数据number | instId: string 道具实例id<br>key: string 键<br>value: number 值 | bool: boolean 是否成功 |
| [SetObjCustomData](pages/apis/item.md#setobjcustomdata) | 侧栏 | 设置道具实例的自定义数据Object | instId: string 道具实例id<br>key: string 键<br>value: table 值 | bool: boolean 是否成功 |
| [SetArrayCustomData](pages/apis/item.md#setarraycustomdata) | 侧栏 | 设置道具实例的自定义数据Array | instId: string 道具实例id<br>key: string 键<br>value: table 数组 | bool: boolean 是否成功 |
| [GetStringCustomData](pages/apis/item.md#getstringcustomdata) | 侧栏 | 获取道具实例的自定义数据string | instId: string 道具实例id<br>key: string 键 | value: string / nil 值 |
| [GetBoolCustomData](pages/apis/item.md#getboolcustomdata) | 侧栏 | 获取道具实例的自定义数据bool | instId: string 道具实例id<br>key: string 键 | value:bool / nil 值 |
| [GetNumberCustomData](pages/apis/item.md#getnumbercustomdata) | 侧栏 | 获取道具实例的自定义数据number | instId: string 道具实例id<br>key: string 键 | value: number / nil 值 |
| [GetObjCustomData](pages/apis/item.md#getobjcustomdata) | 侧栏 | 获取道具实例的自定义数据Object | instId: string 道具实例id<br>key: string 键 | value: table / nil 值 |
| [GetArrayCustomData](pages/apis/item.md#getarraycustomdata) | 侧栏 | 获取道具实例的自定义数据Array | instId: string 道具实例id<br>key: string 键 | value: table / nil 值 |
| [GetItemInstFacade](pages/apis/item.md#getiteminstfacade) | 侧栏 | 获取具有道具实例ID的道具外观 | instId: string 道具实例ID | name: string / nil 道具实例外观 |
| [GetGridAttr](pages/apis/item.md#getgridattr) | 侧栏 | 获取掉落物或者投掷物的格子属性 | objid: number 对象ID<br>attr: number 属性枚举(GridAttr) GridAttr | num: number / nil 属性值 |
| [GetTags](pages/apis/item.md#gettags) | 侧栏 | 获取道具定义中的标签组 | itemid: number / string 道具定义ID或道具预制ID | obj: table / nil 标签组 |

<a id="apis-timeline-timeline"></a>

## Timeline — 剧情动画模块管理接口 Timeline

来源：[剧情动画模块管理接口 Timeline](pages/apis/timeline.md#playforall)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [PlayForAll](pages/apis/timeline.md#playforall) | 侧栏 | 对所有玩家播放Timeline | timelineId: string Timeline 资源id<br>refKind: number 播放参考 0使用默认/1指定位置与旋转/2指定玩家<br>anchorPos: table 锚点位置cm(kind=1/2)<br>anchorYaw: number 锚点朝向度(kind=1/2) | code: number C++ 返回(参考系错位为负 TIMELINE_PLAY_REJECT_*，否则 0) |
| [PlayForPlayer](pages/apis/timeline.md#playforplayer) | 侧栏 | 对指定玩家播放Timeline | uin: number 玩家UIN<br>timelineId: string Timeline 资源id<br>reverse: boolean 是否反向播放<br>playToEnd: boolean 是否播放到结尾<br>refKind: number 播放参考 0使用默认/1指定位置与旋转/2指定玩家<br>anchorPos: table 锚点位置cm(kind=1/2)<br>anchorYaw: number 锚点朝向度(kind=1/2) | code: number C++ 返回(参考系错位为负 TIMELINE_PLAY_REJECT_*，否则 0) |
| [Pause](pages/apis/timeline.md#pause) | 侧栏 | 暂停指定玩家的Timeline播放 | uin: number 玩家UIN<br>timelineId: string Timeline 资源id | code: boolean 成功(true) |
| [Resume](pages/apis/timeline.md#resume) | 侧栏 | 恢复指定玩家的Timeline播放 | uin: number 玩家UIN<br>timelineId: string Timeline 资源id | code: boolean 成功(true) |
| [SkipForPlayer](pages/apis/timeline.md#skipforplayer) | 侧栏 | 跳过指定玩家当前正在播放的Timeline | uin: number 玩家UIN | code: boolean 成功(true) |
| [GetPlayerState](pages/apis/timeline.md#getplayerstate) | 侧栏 | 获取玩家Timeline播放状态 | uin: number 玩家UIN<br>timelineId: string Timeline 资源id | state: number 播放状态(0空闲 1播放中 2暂停) |
| [IsAllFinished](pages/apis/timeline.md#isallfinished) | 侧栏 | 检查所有玩家是否都已播放完成指定Timeline | timelineId: string Timeline 资源 id | code: boolean 全部完成(true) |

<a id="apis-displayboard-displayboard"></a>

## DisplayBoard — 显示板模块管理接口 DisplayBoard

来源：[显示板模块管理接口 DisplayBoard](pages/apis/displayboard.md#settext)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetText](pages/apis/displayboard.md#settext) | 侧栏 | 设置显示板文本 | playerid: number 玩家ID（0表示全局设置，非0表示指定玩家）<br>objId: number 显示板对象ID<br>text: string 文本内容 | bool: boolean 是否设置成功 |
| [GetText](pages/apis/displayboard.md#gettext) | 侧栏 | 获取显示板文本 | playerid: number 玩家ID（必须为非0的有效玩家）<br>objId: number 显示板对象ID | txt: string 文本内容；获取失败时返回nil |
| [SetImage](pages/apis/displayboard.md#setimage) | 侧栏 | 设置显示板图片 | playerid: number 玩家ID（0表示全局设置，非0表示指定玩家）<br>objId: number 显示板对象ID<br>property: number 图片属性(DisplayBoardImgAttr) DisplayBoardImgAttr<br>image: string 图片资源ID或路径 | bool: boolean 是否设置成功 |
| [GetImage](pages/apis/displayboard.md#getimage) | 侧栏 | 获取显示板图片 | playerid: number 玩家ID（必须为非0的有效玩家）<br>objId: number 显示板对象ID<br>property: number 图片属性(DisplayBoardImgAttr) DisplayBoardImgAttr | bool: boolean 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil |
| [SetNumberAttr](pages/apis/displayboard.md#setnumberattr) | 侧栏 | 设置显示板数值属性 | playerid: number 玩家ID（0表示全局设置，非0表示指定玩家）<br>objId: number 显示板对象ID<br>property: number 数值属性(DisplayBoardNumAttr) DisplayBoardNumAttr<br>value: number 属性值 | bool: boolean 是否设置成功 |
| [GetNumberAttr](pages/apis/displayboard.md#getnumberattr) | 侧栏 | 获取显示板数值属性 | playerid: number 玩家ID（必须为非0的有效玩家）<br>objId: number 显示板对象ID<br>property: number 数值属性(DisplayBoardNumAttr) DisplayBoardNumAttr | bool: boolean 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil |
| [SetColor](pages/apis/displayboard.md#setcolor) | 侧栏 | 设置显示板颜色 | playerid: number 玩家ID（0表示全局设置，非0表示指定玩家）<br>objId: number 显示板对象ID<br>property: number 颜色属性(DisplayBoardColorAttr) DisplayBoardColorAttr<br>color:any颜色值(数值、十六进制字符串或RGB表) | bool: boolean 是否设置成功 |
| [GetColor](pages/apis/displayboard.md#getcolor) | 侧栏 | 获取显示板颜色 | playerid: number 玩家ID（必须为非0的有效玩家）<br>objId: number 显示板对象ID<br>property: number 颜色属性(DisplayBoardColorAttr) DisplayBoardColorAttr | bool: boolean 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil |
| [SmoothChangeAttr](pages/apis/displayboard.md#smoothchangeattr) | 侧栏 | 平滑修改显示板属性 | playerid: number 玩家ID（0表示全局设置，非0表示指定玩家）<br>objid: number 显示板对象ID<br>property: number 数值属性(DisplayBoardNumAttr) DisplayBoardNumAttr<br>time: number 过渡时长<br>ptype: number 变化类型(1增加、2减少、其他为设置目标值)<br>value: number 目标值或变化量 | bool: boolean 是否开始平滑修改成功 |
| [GenTxtBoardCfg](pages/apis/displayboard.md#gentxtboardcfg) | 侧栏 | 生成文字显示板配置 | txt: string 文本内容<br>autoSize: number 是否自动缩放文字(DisplayBoardAutoSize) DisplayBoardAutoSize<br>fontSize: number 字体大小<br>color:any文字颜色(数值、十六进制字符串或RGB表)<br>richText: boolean 是否启用富文本 | cfg: table 可传入CreateByPos或ReplaceByCfg的显示板配置 |
| [GenImgBoardCfg](pages/apis/displayboard.md#genimgboardcfg) | 侧栏 | 生成图片显示板配置 | image: string 图片资源ID或路径<br>fillMode: number 图片填充方式(ImageFillType) ImageFillType | cfg: table 可传入CreateByPos或ReplaceByCfg的显示板配置 |
| [GenProgressBoardCfg](pages/apis/displayboard.md#genprogressboardcfg) | 侧栏 | 生成进度条显示板配置 | minVal: number 最小值<br>maxVal: number 最大值<br>curVal: number 当前值<br>progressColor:any进度颜色<br>progressBgColor:any进度背景颜色<br>progressBgColorType: number 进度条类型(UIProgressType) UIProgressType<br>direction: number UI进度条方向(UIBarProgressDirection或UIRowProgressDirection) UIBarProgressDirection | cfg: table 可传入CreateByPos或ReplaceByCfg的显示板配置 |
| [GenCustomUIBoardCfg](pages/apis/displayboard.md#gencustomuiboardcfg) | 侧栏 | 生成自定义UI显示板配置 | CustomUi: string 自定义UI工程ID | cfg: table 可传入CreateByPos或ReplaceByCfg的显示板配置 |
| [SetVisible](pages/apis/displayboard.md#setvisible) | 侧栏 | 设置显示板可见性 | playerid: number 玩家ID（0表示全局设置，非0表示指定玩家）<br>objid: number 显示板对象ID<br>visible: boolean 是否显示 | bool: boolean 是否设置成功 |
| [CreateByPos](pages/apis/displayboard.md#createbypos) | 侧栏 | 创建显示板 | pos:table:创建位置{x:number,y:number,z:number}<br>cfg: table 显示板配置<br>offset:table:显示板相对偏移（米）{x:number,y:number,z:number}<br>rot:table:显示板相对旋转（度）{x:number,y:number,z:number}<br>absoluteScale:table:显示板绝对世界缩放{x:number,y:number,z:number} | objId: number 创建的显示板对象ID；创建或应用配置失败时返回nil |
| [ReplaceByCfg](pages/apis/displayboard.md#replacebycfg) | 侧栏 | 替换显示板配置 | playerid: number 玩家ID（0表示全局设置，非0表示指定玩家）<br>objId: number 显示板对象ID<br>cfg: table 显示板配置 | bool: boolean 是否替换成功 |
| [IsVisible](pages/apis/displayboard.md#isvisible) | 侧栏 | 获取显示板可见性 | playerid: number 玩家ID（必须为非0的有效玩家）<br>objid: number 显示板对象ID | bool: boolean 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil |
| [GetType](pages/apis/displayboard.md#gettype) | 侧栏 | 获取显示板类型 | playerid: number 玩家ID（必须为非0的有效玩家）<br>objid: number 显示板对象ID | bool: boolean 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil |
| [GetInterface](pages/apis/displayboard.md#getinterface) | 侧栏 | 获取显示板界面 | playerid: number 玩家ID（必须为非0的有效玩家）<br>objid: number 显示板对象ID | bool: boolean 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil |

<a id="cmp-chest"></a>

## Chest — Chest组件接口 Chest

来源：[方块对象组件接口](pages/cmpapis/block.md#component-chest)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [OpenBox](pages/cmpapis/block.md#chest-openbox) | 侧栏 | 打开储物箱 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。<br>playerId: Mini.Player 玩家ID，可传数值字符串。 | result: boolean&#124;nil 开箱请求成功返回 true；位置缺失、玩家 ID 无效或下游开箱失败为 false；编辑模式为 nil。现有元数据未声明返回槽。 |
| [CloseBox](pages/cmpapis/block.md#chest-closebox) | 侧栏 | 关闭储物箱 | pos: any 方块坐标（触发器自动传入，脚本调用时需提供）。<br>playerId: Mini.Player 玩家ID，可传数值字符串。 | result: boolean&#124;nil 找到玩家且调用 closeContainerAndNotifyUI 后为 true；玩家 ID 无效、玩家或方法不存在为 false；编辑模式为 nil，不等待客户端关闭完成。 |
| [ClearBox](pages/cmpapis/block.md#chest-clearbox) | 侧栏 | 清空储物箱 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。 | result: boolean&#124;nil 找到容器并执行 clear 后为 true；位置无效、世界或容器不存在等失败为 false；编辑模式为 nil。 |
| [SpawnItem](pages/cmpapis/block.md#chest-spawnitem) | 侧栏 | 生成物品 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。<br>itemType: Mini.Item 道具配置ID或自定义资源AssetId。<br>count: Mini.Number 生成数量，大于0。 | result: Mini.Number 正常下游调用返回实际加入数量（可能为 0）；位置/数量检查失败或道具禁止脚本使用为 false；资源转换失败、世界/容器不存在或编辑模式等情况为 nil。 |
| [RemoveItem](pages/cmpapis/block.md#chest-removeitem) | 侧栏 | 移除物品 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。<br>itemType: Mini.Item 道具配置ID或自定义资源AssetId。<br>count: Mini.Number 移除数量，大于0。 | result: Mini.Bool 实际 Lua 返回 boolean：找到容器并调用移除为 true，位置/数量/资源/世界/容器无效等为 false；编辑模式为 nil。返回槽表达执行标志，true 不表示移除了请求数量。 |
| [PutItem](pages/cmpapis/block.md#chest-putitem) | 侧栏 | 放入物品 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。<br>playerId: Mini.Player 玩家ID，可传数值字符串。<br>itemType: Mini.Item 道具配置ID或自定义资源AssetId。<br>count: Mini.Number 放入数量，大于0，受持有量和箱子容量限制。 | result: Mini.Number 返回实际入箱数量（正数）；位置/参数/资源检查失败、无持有量或未实际入箱时为 false；编辑模式为 nil。数量不代表玩家背包实际扣除已核验。 |
| [TakeItem](pages/cmpapis/block.md#chest-takeitem) | 侧栏 | 取出物品 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。<br>playerId: Mini.Player 玩家ID，可传数值字符串。<br>itemType: Mini.Item 道具配置ID或自定义资源AssetId。<br>count: Mini.Number 取出数量，大于0，受存量和背包空间限制。 | result: Mini.Number 返回实际加入玩家背包的数量（正数）；位置/参数/资源检查失败、无空间/存量或未实际加入时为 false；编辑模式为 nil。数量不代表箱内实际扣除已核验。 |
| [GetGridCount](pages/cmpapis/block.md#chest-getgridcount) | 侧栏 | 获取格子数量 | pos: any 方块坐标（触发器自动传入，脚本调用时需提供）。 | result: Mini.Number 原样返回 maxgridcount；预设枚举为 5、10、30、60。没有额外的容器存在性检查。 |
| [GetUsedGridCount](pages/cmpapis/block.md#chest-getusedgridcount) | 侧栏 | 已使用格子数量 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。 | result: Mini.Number 返回扫描范围内道具 ID 非 0 且数量大于 0 的格子数；位置无效或首格查询失败为 0，不区分空箱与查询失败。 |
| [GetFreeGridCount](pages/cmpapis/block.md#chest-getfreegridcount) | 侧栏 | 剩余空格数量 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。 | result: Mini.Number 返回扫描范围内剩余空格数；位置无效或首格查询失败为 0，不区分满箱与查询失败。 |

<a id="cmp-model"></a>

## Model — 模型组件接口 Model

来源：[方块对象组件接口](pages/cmpapis/block.md#component-model)（侧栏）、[实体对象组件接口](pages/cmpapis/entity.md#component-model)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-model)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-model)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [AddAvatarPartModel](pages/cmpapis/block.md#model-addavatarpartmodel) | 侧栏 | 添加Avatar部件 | ePart: Mini.Number Avatar部位编号，见Avatar_Parts枚举。<br>idModel: Mini.Number Avatar模型ID；非正值用于隐藏部件。 | 未声明。 |
| [AlterAvatarPartColor](pages/cmpapis/block.md#model-alteravatarpartcolor) | 侧栏 | 请求按三个遮罩区域修改 Avatar 部件颜色，贴图可能异步加载；无返回值 | idModel: number Avatar模型ID。<br>ePart: number Avatar部位编号。<br>aMaskToColors: table 遮罩1～3的RGB数组，每项为{r,g,b}，通道通常0～1；缺项跳过。 | 未声明（简写开放配置未提供返回类型）。 |
| [AddAnchorMeshItemWithParam](pages/cmpapis/block.md#model-addanchormeshitemwithparam) | 侧栏 | 按挂点新增子部件 | modelStr: Mini.Model 模型资源串，如UGCPackage_s_资源ID或mob_3101。<br>anchorId: Mini.Number 挂点编号，见GunAnchorType或AvatarAnchorType。<br>partType: Mini.Number 部件类型：0普通，1 Avatar。 | result: Mini.Number 返回新增部件从1开始的编号，亦为追加后的部件数量；缺少对象、组件或实体导致追加失败时返回0。 |
| [HasAnchorMesh](pages/cmpapis/block.md#model-hasanchormesh) | 侧栏 | 检查挂点子部件 | anchorId: Mini.Number 枪械或Avatar挂点编号。 | result: Mini.Bool 存在至少一个匹配项返回true；参数无效、未找到或缺少对象/组件返回false。 |
| [SetSkinAnchorItemModel](pages/cmpapis/block.md#model-setskinanchoritemmodel) | 侧栏 | 设置肤色子部件模型 | modelStr: Mini.Model 贴图模型资源串；空字符串恢复原贴图。 | 未声明。 |
| [GetAnchorMeshIdByType](pages/cmpapis/block.md#model-getanchormeshidbytype) | 侧栏 | 获取挂点子部件索引 | anchorId: Mini.Number 枪械或Avatar挂点编号。 | result: Mini.Number 返回首个匹配项从0开始的索引；参数无效、未找到或缺少对象/组件时返回-1。 |
| [GetAllAnchorMeshItem](pages/cmpapis/block.md#model-getallanchormeshitem) | 侧栏 | 按当前顺序收集模型组件中的全部原生子部件数据 | 无 | result: table items 从 1 开始的原生子部件数据列表；没有部件或未取得对象/模型组件时为空表。 |
| [SetNeedUpdateSkinEffect](pages/cmpapis/block.md#model-setneedupdateskineffect) | 侧栏 | 设置皮肤特效更新 | flag: Mini.Bool true启用皮肤特效更新，false关闭。 | 未声明。 |
| [SetNeedUpdateRenderYawOffset](pages/cmpapis/block.md#model-setneedupdaterenderyawoffset) | 侧栏 | 设置渲染朝向更新 | flag: Mini.Bool true启用渲染朝向更新，false关闭。 | 未声明。 |
| [SetNeedUpdateLookUp](pages/cmpapis/block.md#model-setneedupdatelookup) | 侧栏 | 设置头部视线更新 | flag: Mini.Bool true允许头部视线更新，false关闭。 | 未声明。 |
| [SetVisibility](pages/cmpapis/block.md#model-setvisibility) | 侧栏 | 设置模型可见性 | value: Mini.Bool true显示，false隐藏。<br>forceSet: Mini.Bool 强制设置，默认false；同值仍会跳过。 | 未声明。 |
| [GetBonePositionByName](pages/cmpapis/block.md#model-getbonepositionbyname) | 侧栏 | 获取骨骼世界坐标 | name: Mini.String 主模型中的真实骨骼名称。 | result: Mini.Bool 首个返回值为是否找到骨骼；成功还返回原生世界坐标X/Y/Z，失败时为false,0,0,0。缺少对象、组件、绑定、主模型、骨架或骨骼均视为失败；后3个返回值未单独声明类型槽。 |
| [SetSubMeshVisible](pages/cmpapis/block.md#model-setsubmeshvisible) | 侧栏 | 设置身体子网格可见性 | name: Mini.String 角色身体的子网格名称。<br>isshow: Mini.Bool true显示，false隐藏，默认false。 | result: Mini.Bool 存在目标网格时返回身体显示接口结果；名称类型错误、无对象或找不到网格时返回false。 |
| [SetCustomModel](pages/cmpapis/block.md#model-setcustommodel) | 侧栏 | 设置自定义模型启用 | value: Mini.Bool true启用自定义模型，false禁用。 | result: Mini.Bool 布尔参数且调用到模型组件时返回true；缺少对象或组件时返回false；参数类型错误时实际返回nil。 |
| [SetAnchorMeshColor](pages/cmpapis/block.md#model-setanchormeshcolor) | 侧栏 | 设置子部件染色 | r: Mini.Number 红通道，通常0～1。<br>g: Mini.Number 绿通道，通常0～1。<br>b: Mini.Number 蓝通道，通常0～1。<br>iMesh: Mini.Number 子部件编号，从1开始，0不表示全部。<br>ePart: Mini.Number Avatar部位编号。<br>idModel: Mini.Number 原贴图与遮罩使用的Avatar模型ID。<br>iMask: Mini.Number 染色遮罩编号：1、2、3。 | 未声明。 |
| [SetAnchorMeshVisiblity](pages/cmpapis/block.md#model-setanchormeshvisiblity) | 侧栏 | 设置子部件可见性 | iMesh: Mini.Number 子部件编号，从1开始；小于等于0表示全部。<br>visible: Mini.Bool true显示，false隐藏。 | 未声明。 |
| [GetModelData](pages/cmpapis/block.md#model-getmodeldata) | 侧栏 | 获取完整模型数据 | 无 | result: Mini.String 返回紧凑JSON字符串；底层无组件数据时为空字符串，缺少对象或模型组件时返回nil。 |
| [SetAnchorMeshGroup](pages/cmpapis/block.md#model-setanchormeshgroup) | 侧栏 | 用 Mini.Array(Mini.CustomData) 替换当前子部件组，并重建属性变更监听；无返回值 | value: userdata Mini.Array(Mini.CustomData)部件组；位置用场景单位、旋转用度，空数组清空。 | 未声明（简写开放配置未提供返回类型）。 |
| [GetModel](pages/cmpapis/block.md#model-getmodel) | 侧栏 | 获取模型 | 无 | result: Mini.Model 返回模型资源串；未取得对象或模型组件时返回 nil。 |
| [SetModel](pages/cmpapis/block.md#model-setmodel) | 侧栏 | 设置模型 | value: Mini.Model 类型_标识形式的模型资源串，如mob_3101或itemprefab_预制ID。 | result: boolean&#124;nil 本声明不开放返回槽。非字符串、缺下划线或解锁检查失败返回false；预制、模板、肤色部件分支返回底层结果，对象/组件数据分支返回布尔值，普通已解锁资源提交后为true；道具/方块及缺少组件等底部路径返回nil。失败前也可能已清理缓存或旧部件。 |
| [GetColor](pages/cmpapis/block.md#model-getcolor) | 侧栏 | 获取颜色 | index: Mini.Number 材质序号，从1开始。 | result: Mini.Color 返回小写 0xrrggbb 字符串；索引越界时为 0xffffff，未取得对象或模型组件时为 nil。 |
| [SetColor](pages/cmpapis/block.md#model-setcolor) | 侧栏 | 设置颜色 | index: Mini.Number 材质序号，从1开始，0表示全部。<br>value: Mini.Color RGB数值、十六进制串或{r,g,b}，通道0～255，忽略Alpha。 | 未声明。 |
| [GetAlpha](pages/cmpapis/block.md#model-getalpha) | 侧栏 | 获取材质透明度 | index: Mini.Number 材质序号，从1开始。 | result: Mini.Number 返回 0～1 的材质不透明度；索引越界时底层返回 0，未取得对象或模型组件时返回 1.0。 |
| [SetAlpha](pages/cmpapis/block.md#model-setalpha) | 侧栏 | 设置材质透明度 | index: Mini.Number 材质序号，从1开始，0表示全部。<br>value: Mini.Number 不透明度，0透明、1不透明；超范围截断。 | 未声明。 |
| [PlayAni](pages/cmpapis/block.md#model-playani) | 侧栏 | 播放动画 | tag: Mini.ModelAction 模型动画名称或编号。<br>speed: Mini.Number 播放速度倍率，1为原速。<br>isLoop: Mini.Bool true循环播放，false单次播放。 | result: boolean 本声明不开放返回槽。参数无效、缺少对象/组件或动画绑定时返回false；其他情况返回底层布尔结果，当前底层提交后为true，不确认动画存在或播放完成。 |
| [AddAnchorMeshItemForTrigger](pages/cmpapis/block.md#model-addanchormeshitemfortrigger) | 侧栏 | 新增子部件 | modelStr: Mini.Model 子部件模型资源串，如mob_3101。<br>boneName: Mini.SkeletonPoint 骨骼挂点名称；为空时使用头部挂点。<br>pos: Mini.Vec3 挂点相对位置{x,y,z}，场景单位；省略不设置。<br>scale: Mini.Scale 各轴缩放{x,y,z}，1为原大小；省略不设置。<br>rotate: Mini.Rotation 局部欧拉角{x,y,z}，单位度；省略不设置。<br>partName: Mini.String 子部件名称，允许重名；省略时自动命名。 | 未声明。 |
| [RemoveAnchorMeshItemByBoneName](pages/cmpapis/block.md#model-removeanchormeshitembybonename) | 侧栏 | 删除子部件（骨骼） | boneName: Mini.SkeletonPoint 需要删除的骨骼挂点名称。 | 未声明。 |
| [RemoveAnchorMeshItemByName](pages/cmpapis/block.md#model-removeanchormeshitembyname) | 侧栏 | 删除子部件（部件名） | partName: Mini.String 需要删除的子部件名称；重名项一起删除。 | 未声明。 |
| [RemoveAnchorMeshItem](pages/cmpapis/block.md#model-removeanchormeshitem) | 侧栏 | 删除子部件（编号） | index: Mini.Number 子部件编号，从1开始；小于等于0删除全部。 | 未声明。 |
| [SetAnchorMeshItemAttribute](pages/cmpapis/block.md#model-setanchormeshitemattribute) | 侧栏 | 修改子部件 | index: Mini.Number 子部件编号，从1开始；小于等于0修改全部。<br>modelStr: Mini.Model 子部件模型资源串，如mob_3101。<br>boneName: Mini.SkeletonPoint 骨骼挂点名称；为空时保留原挂点。<br>pos: Mini.Vec3 挂点相对位置{x,y,z}，场景单位；省略保留原值。<br>scale: Mini.Scale 各轴缩放{x,y,z}，1为原大小；省略保留原值。<br>rotate: Mini.Rotation 局部欧拉角{x,y,z}，单位度；省略保留原值。<br>partName: Mini.String 子部件名称，允许重名；省略保留原名。 | 未声明。 |
| [SetSubModelVisible](pages/cmpapis/block.md#model-setsubmodelvisible) | 侧栏 | 设置子模型可见性 | name: Mini.String 当前模型中的子模型名称。<br>visible: Mini.Bool true显示、false隐藏；兼容字符串true/false。 | result: boolean 本声明不开放返回槽。参数有效且调用到模型组件时返回true，仅表示已提交；参数类型错误或缺少对象/组件时返回false，不验证子模型名称是否存在。 |
| [SetMatVector2f](pages/cmpapis/block.md#model-setmatvector2f) | 侧栏 | 设置材质着色器的2维向量属性；无返回值，底层布尔结果不向上传递 | index: number 材质序号，从1开始，0表示全部。<br>key: string 着色器二维向量属性名。<br>valueTable: table 二维向量{x,y}，单位由着色器属性定义。 | 未声明（简写开放配置未提供返回类型）。 |
| [SetMatVector3f](pages/cmpapis/block.md#model-setmatvector3f) | 侧栏 | 设置材质三维向量 | index: Mini.Number 材质序号，从1开始，0表示全部。<br>key: Mini.String 着色器三维向量属性名。<br>valueTable: Mini.Vec3 三维向量{x,y,z}，单位由着色器属性定义。 | 未声明。 |
| [SetMatVector4f](pages/cmpapis/block.md#model-setmatvector4f) | 侧栏 | 设置材质着色器的4维向量属性；无返回值，底层布尔结果不向上传递 | index: number 材质序号，从1开始，0表示全部。<br>key: string 着色器四维向量属性名。<br>valueTable: table 四维向量{x,y,z,w}，单位由着色器属性定义。 | 未声明（简写开放配置未提供返回类型）。 |
| [SetMatColor](pages/cmpapis/block.md#model-setmatcolor) | 侧栏 | 设置材质颜色属性 | index: Mini.Number 材质序号，从1开始，0表示全部。<br>key: Mini.String 着色器颜色属性名。<br>valueTable: Mini.Color RGBA颜色表{r,g,b,a}，四通道必填，通常0～255。 | 未声明。 |
| [SetMatFloat](pages/cmpapis/block.md#model-setmatfloat) | 侧栏 | 设置材质数值属性 | index: Mini.Number 材质序号，从1开始，0表示全部。<br>key: Mini.String 着色器数值属性名。<br>value: Mini.Number 属性数值，单位和范围由着色器定义。 | 未声明。 |
| [SetMatBool](pages/cmpapis/block.md#model-setmatbool) | 侧栏 | 设置材质布尔属性 | index: Mini.Number 材质序号，从1开始，0表示全部。<br>key: Mini.String 着色器关键字名称。<br>value: Mini.Bool true启用关键字，false关闭。 | 未声明。 |
| [SetMatTexture](pages/cmpapis/block.md#model-setmattexture) | 侧栏 | 设置材质贴图属性 | index: Mini.Number 材质序号，从1开始，0表示全部。<br>key: Mini.String 非空的着色器贴图属性名。<br>value: Mini.String 贴图标识：8_云资源两段ID、0_内置UI资源ID或本地资源路径。 | 未声明。 |
| [GetMatColor](pages/cmpapis/block.md#model-getmatcolor) | 侧栏 | 获取材质颜色属性 | index: Mini.Number 材质序号，从1开始。<br>key: Mini.String 着色器颜色属性名。 | result: Mini.Color 返回含r/g/b/a的表，底层归一化通道各乘255，不取整；编号越界或未找到属性时四通道均为255。参数类型错误或缺少对象/组件时返回nil。 |
| [GetMatFloat](pages/cmpapis/block.md#model-getmatfloat) | 侧栏 | 获取材质数值属性 | index: Mini.Number 材质序号，从1开始。<br>key: Mini.String 着色器数值属性名。 | result: Mini.Number 返回记录或材质中的数值；编号越界或未找到属性时为1.0，参数类型错误或缺少对象/组件时返回nil。 |
| [GetMatBool](pages/cmpapis/block.md#model-getmatbool) | 侧栏 | 获取材质布尔属性 | index: Mini.Number 材质序号，从1开始。<br>key: Mini.String 着色器关键字名称。 | result: Mini.Bool 返回关键字状态；编号越界、关键字不存在或未启用时为false，参数类型错误或缺少对象/组件时为nil。 |
| [GetMatVector2f](pages/cmpapis/block.md#model-getmatvector2f) | 侧栏 | 读取材质着色器的2维向量属性；先读组件记录，客户端可回退读取材质 | index: number 材质序号，从1开始。<br>key: string 着色器二维向量属性名。 | result: table&#124;nil value 含 x/y 数值字段的表，返回原始分量；编号越界或未找到属性时为零向量，参数类型错误或缺少对象/组件时为 nil。 |
| [GetMatVector3f](pages/cmpapis/block.md#model-getmatvector3f) | 侧栏 | 获取材质三维向量 | index: Mini.Number 材质序号，从1开始。<br>key: Mini.String 着色器三维向量属性名。 | result: Mini.Vec3 返回含x/y/z的原始数值表；编号越界或未找到属性时各分量均为0，参数类型错误或缺少对象/组件时为nil。 |
| [GetMatVector4f](pages/cmpapis/block.md#model-getmatvector4f) | 侧栏 | 读取材质着色器的4维向量属性；先读组件记录，客户端可回退读取材质 | index: number 材质序号，从1开始。<br>key: string 着色器四维向量属性名。 | result: table&#124;nil value 含 x/y/z/w 数值字段的表，返回原始分量；编号越界或未找到属性时为零向量，参数类型错误或缺少对象/组件时为 nil。 |
| [IsMatInited](pages/cmpapis/block.md#model-ismatinited) | 侧栏 | 查询材质初始化状态 | 无 | result: Mini.Bool 底层不再等待模型加载时返回true；仍在等待或缺少对象/组件时返回false。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [model](pages/cmpapis/block.md#model-properties) | 侧栏 | Mini.Model | 读写 | "" | 模型；当前模型资源标识字符串，默认空串；写入经SetModel清理材质和子部件缓存并请求换模，资源加载与最终显示异步完成，失败分支也可能已产生清理副作用。 |
| [materialCount](pages/cmpapis/block.md#model-properties) | 侧栏 | Mini.Number | 只读 | 0 | 材质数量；只读的当前模型子网格材质数量；通过GetSubmeshNum读取，缺少对象或模型组件时返回-1，不证明模型已显示。 |

<a id="cmp-summonmobblock"></a>

## SummonMobBlock — 召唤生物方块组件接口 SummonMobBlock

来源：[方块对象组件接口](pages/cmpapis/block.md#component-summonmobblock)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SummonAt](pages/cmpapis/block.md#summonmobblock-summonat) | 侧栏 | 召唤生物 | pos: table&#124;userdata 方块坐标（触发器自动传入，脚本调用时需提供）。 | result: Mini.Mob 创建列表首项作为新生物对象 ID 返回；编辑模式、位置格式不符/缺坐标、无地图、原位置为空或创建未返回对象时为 nil。取整后 y<=0 时创建路径拒绝生物，但原方块已被删除。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [mobType](pages/cmpapis/block.md#summonmobblock-properties) | 侧栏 | Mini.MobType | 只读 | 3400 | 召唤生物；召唤时使用的生物预制类型，供开发者只读查询；召唤方块被移除后才尝试创建生物。 |
| [detectRange](pages/cmpapis/block.md#summonmobblock-properties) | 侧栏 | Mini.Number | 只读 | 3 | 检测范围(格)；自动召唤检测玩家的逐轴距离上限（格），形成方块坐标附近的立方体范围；主动交互或SummonAt忽略此范围，只读。；配置范围：1～64 |
| [summonProbability](pages/cmpapis/block.md#summonmobblock-properties) | 侧栏 | Mini.Number | 只读 | 50 | 召唤概率；每次自动检测到范围内玩家时召唤的百分比概率，0不自动召唤、100必定尝试；主动交互或SummonAt忽略此概率，只读。；配置范围：0～100 |
| [checkInterval](pages/cmpapis/block.md#summonmobblock-properties) | 侧栏 | Mini.Number | 只读 | 1 | 检测间隔(s)；自动召唤检测间隔（秒），由方块tick累计时间控制；主动交互或SummonAt不受该间隔限制，只读。；配置范围：0.2～30 |

<a id="cmp-tag"></a>

## Tag — 标签组件接口 Tag

来源：[方块对象组件接口](pages/cmpapis/block.md#component-tag)（侧栏）、[实体对象组件接口](pages/cmpapis/entity.md#component-tag)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-tag)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-tag)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [AddTag](pages/cmpapis/block.md#tag-addtag) | 侧栏 | 添加标签 | tags: Mini.Tag 标签字符串或数组；仅含字母、数字、下划线和点。<br>icount: Mini.Number 引用计数，默认1；小于等于0按1处理。 | result: Mini.Bool 至少一个字符串标签被底层添加时返回true（包含已有标签计数增加）；方块对象、无组件、标签无法转换或没有可添加项时返回false。 |
| [DeleteTag](pages/cmpapis/block.md#tag-deletetag) | 侧栏 | 删除标签 | tags: Mini.Tag 要删除的标签字符串或数组。<br>icount: Mini.Number 删除的引用计数，默认0；小于等于0完整删除。 | result: Mini.Bool 至少一个指定标签存在且被底层处理时为true，不代表所有标签都存在或均已完全移除；方块、无组件、输入无法转换或全未命中时为false。 |
| [ClearTag](pages/cmpapis/block.md#tag-cleartag) | 侧栏 | 清空标签 | 无 | result: Mini.Bool 底层标签组件存在并调用Clear后返回nil；方块对象或组件不可用时返回false。现有Mini.Bool声明保留，实际成功分支不是true。 |
| [HasTag](pages/cmpapis/block.md#tag-hastag) | 侧栏 | 查找标签 | tags: Mini.Tag 要查找的标签字符串或数组。<br>mathcmode: Mini.Number 匹配方式：1（All）全部，2（Any）任意，必填。<br>bexactmatch: Mini.Bool true精确匹配，false前缀匹配，必填。 | result: Mini.Bool 符合所选全部/任意及精确/前缀规则时为true；未命中、标签为空或无法转换、匹配方式非number、精确标志非boolean、方块预制编辑对象或无组件时为false。 |
| [GetTag](pages/cmpapis/block.md#tag-gettag) | 侧栏 | 获取标签 | 无 | result: Mini.Array （元素类型： Mini.Tag ） 非方块有标签时返回字符串数组table，顺序未保证；无标签或无组件时返回nil。方块预制编辑对象返回nil，其他方块转发Service.Item:GetTags的数组或nil。 |

<a id="cmp-area"></a>

## Area — 区域组件接口 Area

来源：[实体对象组件接口](pages/cmpapis/entity.md#component-area)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetBoxSize](pages/cmpapis/entity.md#area-setboxsize) | 侧栏 | 设置区域盒子尺寸 | size: Mini.Vec3 盒子尺寸{x=x,y=y,z=z}（格），不含对象缩放。 | 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [boxSize](pages/cmpapis/entity.md#area-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(1,1,1) | 大小；对象区域未缩放的三轴尺寸（格）；读取底层区域盒子，写入后由区域更新周期按世界缩放及位置更新检测范围，不确认本次调用内完成同步。 |

<a id="cmp-effect"></a>

## Effect — 特效组件接口 Effect

来源：[实体对象组件接口](pages/cmpapis/entity.md#component-effect)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [PlayParticle](pages/cmpapis/entity.md#effect-playparticle) | 侧栏 | 设置特效并播放 | value: Mini.Effect 特效ID或路径；none、0、-1002或空串停止。<br>force: Mini.Bool 是否强制重播，默认false。<br>offsetY: Mini.Number Y轴偏移（格），必填。<br>bLoop: Mini.Bool 是否循环播放，默认false。 | 未声明。 |
| [SetIsLoop](pages/cmpapis/entity.md#effect-setisloop) | 侧栏 | 设置粒子循环 | value: Mini.Bool 是否循环播放，true循环、false不循环。 | 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。 |
| [PlayBodyEffectById](pages/cmpapis/entity.md#effect-playbodyeffectbyid) | 侧栏 | 播放身体特效 | value: Mini.Effect 特效ID或名称。<br>scale: Mini.Number 缩放倍率，默认1。<br>ptime: Mini.Number 时长（秒），默认-1。 | result: Mini.Bool 找到特效名称且底层组件存在、已调用播放接口时为true；资源类型错误、数字ID无定义或组件缺失时为false。 |
| [StopBodyEffectById](pages/cmpapis/entity.md#effect-stopbodyeffectbyid) | 侧栏 | 停止身体特效 | value: Mini.Effect 特效ID或名称。 | result: Mini.Bool 找到特效名称且底层组件存在、已调用停止接口时为true；资源类型错误、数字ID无定义或组件缺失时为false。 |
| [PlayEffectParticleForUin](pages/cmpapis/entity.md#effect-playeffectparticleforuin) | 侧栏 | 为指定玩家播放粒子特效 | uin: Mini.Player 目标玩家uin。<br>particleId: Mini.Effect 特效ID或路径；0或空串不处理。 | result: Mini.Bool 底层组件存在且particleId为number或string时为true；组件缺失或类型不符时为false。 |
| [StopEffectParticleForUin](pages/cmpapis/entity.md#effect-stopeffectparticleforuin) | 侧栏 | 请求停止指定玩家粒子特效 | uin: Mini.Player 目标玩家uin。 | result: Mini.Bool 始终为true，包括底层组件缺失或底层忽略空资源请求的情况。 |
| [SetParticleId](pages/cmpapis/entity.md#effect-setparticleid) | 侧栏 | 设置粒子特效资源 | value: Mini.Effect 特效ID或路径；none、0、-1002或空串停止。<br>force: Mini.Bool 是否强制重播，默认false。<br>offsetY: Mini.Number Y轴偏移（底层单位），默认0。<br>bLoop: Mini.Bool 是否循环播放，默认false。 | 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [particleId](pages/cmpapis/entity.md#effect-properties) | 侧栏 | Mini.Effect | 读写 | 0 | 特效；对象的粒子特效ID或路径；写入时沿用当前循环开关并请求播放，none、0、-1002或空串用于停止；相同资源可能跳过，不确认最终显示。 |
| [isLoop](pages/cmpapis/entity.md#effect-properties) | 侧栏 | Mini.Bool | 读写 | true | 循环；粒子循环开关，默认true；写入boolean且值改变时底层可重播已有资源，偏移使用底层默认0。 |

<a id="cmp-physics"></a>

## Physics — 物理组件接口 Physics

来源：[实体对象组件接口](pages/cmpapis/entity.md#component-physics)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [colliderShapeEnter](pages/cmpapis/entity.md#physics-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 碰撞盒 |
| [phyMaterialEnter](pages/cmpapis/entity.md#physics-properties) | 侧栏 | Mini.GroupView | 读写 | true | 物理材质 |
| [isKinematic](pages/cmpapis/entity.md#physics-properties) | 侧栏 | Mini.Bool | 读写 | false | 运动学刚体 |
| [collideMsg](pages/cmpapis/entity.md#physics-properties) | 侧栏 | Mini.CustomMsg | 读写 | 未声明 | 碰撞消息 |
| [enterMsg](pages/cmpapis/entity.md#physics-properties) | 侧栏 | Mini.CustomMsg | 读写 | 未声明 | 进入消息 |
| [leaveMsg](pages/cmpapis/entity.md#physics-properties) | 侧栏 | Mini.CustomMsg | 读写 | 未声明 | 离开消息 |

<a id="cmp-rebound"></a>

## Rebound — 反弹组件接口 Rebound

来源：[实体对象组件接口](pages/cmpapis/entity.md#component-rebound)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [speed](pages/cmpapis/entity.md#rebound-properties) | 侧栏 | Mini.Number | 读写 | 100 | 弹力；配置范围：0～500 |

<a id="cmp-sound"></a>

## Sound — 音效组件接口 Sound

来源：[实体对象组件接口](pages/cmpapis/entity.md#component-sound)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [PlaySound](pages/cmpapis/entity.md#sound-playsound) | 侧栏 | 播放声音 | 无 | 未声明。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [soundId](pages/cmpapis/entity.md#sound-properties) | 侧栏 | Mini.Sound | 读写 | 0 | 音效源；对象的音效数字ID或路径，默认0；写入时更新底层资源，播放需由玩法开始或PlaySound等流程发起，不确认资源加载完成。 |
| [isLoop](pages/cmpapis/entity.md#sound-properties) | 侧栏 | Mini.Bool | 读写 | 未声明 | 循环；是否循环播放当前音效；写入boolean时更新底层循环配置，实际播放取决于播放流程及客户端条件。 |
| [volume](pages/cmpapis/entity.md#sound-properties) | 侧栏 | Mini.Number | 读写 | 0.5 | 音量；音效音量倍率，面板范围0～1，默认0.5；写入number时传给底层，不代表声音正在播放。；配置范围：0～1 |
| [playingMode](pages/cmpapis/entity.md#sound-properties) | 侧栏 | Sound.playModeType | 读写 | Sound.playModeType.ThreeD | 播放方式；音效播放模式：1为3D空间音效，2为2D音效；写入时更新底层配置，实际播放由播放流程决定。 |
| [playblast](pages/cmpapis/entity.md#sound-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 播放预览 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [Sound.playModeType](pages/cmpapis/entity.md#sound-enum-sound-playmodetype) | 侧栏 | Sound.playModeType.ThreeD 3D<br>Sound.playModeType.TwoD 2D |

<a id="cmp-transform"></a>

## Transform — 变换组件接口 Transform

来源：[实体对象组件接口](pages/cmpapis/entity.md#component-transform)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-transform)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-transform)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetPosition](pages/cmpapis/entity.md#transform-setposition) | 侧栏 | 设置局部坐标 | x: Mini.Vec3 相对父节点的局部坐标，含数值x、y、z，1格对应底层100单位；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，未限制数值范围。<br>y: number&#124;nil y坐标，单位为格；单向量调用时省略，三数值调用时必须提供。<br>z: number&#124;nil z坐标，单位为格；单向量调用时省略，三数值调用时必须提供。 | 未声明。 |
| [GetPosition](pages/cmpapis/entity.md#transform-getposition) | 侧栏 | 获取局部坐标 | 无 | result: Mini.Vec3 返回含x、y、z的Mini.Vec3，表示相对父节点的局部坐标，单位为格；gameObject或Actor不存在时返回nil。 |
| [GetWorldPosition](pages/cmpapis/entity.md#transform-getworldposition) | 侧栏 | 获取世界坐标 | 无 | result: Mini.Vec3 返回含x、y、z的Mini.Vec3，表示世界坐标，单位为格；gameObject或Actor不存在时返回nil。 |
| [SetWorldPosition](pages/cmpapis/entity.md#transform-setworldposition) | 侧栏 | 设置世界坐标 | x: Mini.Vec3 世界坐标，含数值x、y、z，1格对应底层100单位；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，未限制数值范围。<br>y: number&#124;nil y坐标，单位为格；单向量调用时省略，三数值调用时必须提供。<br>z: number&#124;nil z坐标，单位为格；单向量调用时省略，三数值调用时必须提供。 | 未声明。 |
| [GetScale](pages/cmpapis/entity.md#transform-getscale) | 侧栏 | 获取局部缩放 | 无 | result: Mini.Scale 返回含x、y、z的Mini.Vec3，表示相对父节点的局部缩放，1为原尺寸、无单位；gameObject或Actor不存在时返回nil。 |
| [SetScale](pages/cmpapis/entity.md#transform-setscale) | 侧栏 | 设置局部缩放 | x: Mini.Scale 相对父节点的局部三轴倍率，1表示原尺寸，无单位；脚本支持含数值x、y、z的table或x、y、z三个数值，单个userdata不会按向量处理。各轴最小0.01，无代码上限；属性面板0.1至999不是本接口限制。无默认值。<br>y: number&#124;nil y轴倍率；单table调用时省略，三数值调用时必须提供。<br>z: number&#124;nil z轴倍率；单table调用时省略，三数值调用时必须提供。 | 未声明。 |
| [GetWorldScale](pages/cmpapis/entity.md#transform-getworldscale) | 侧栏 | 获取世界缩放 | 无 | result: Mini.Scale 返回含x、y、z的Mini.Vec3，表示世界缩放，1为原尺寸、无单位；gameObject或Actor不存在时返回nil。 |
| [SetWorldScale](pages/cmpapis/entity.md#transform-setworldscale) | 侧栏 | 设置世界缩放 | x: Mini.Scale 世界三轴倍率，1表示原尺寸，无单位；脚本支持含数值x、y、z的table或x、y、z三个数值，单个userdata不会按向量处理。各轴最小0.01，无代码上限；属性面板0.1至999不是本接口限制。无默认值。<br>y: number&#124;nil y轴倍率；单table调用时省略，三数值调用时必须提供。<br>z: number&#124;nil z轴倍率；单table调用时省略，三数值调用时必须提供。 | 未声明。 |
| [GetRotationEuler](pages/cmpapis/entity.md#transform-getrotationeuler) | 侧栏 | 获取局部旋转 | 无 | result: Mini.Rotation 返回含x、y、z的Mini.Vec3，表示相对父节点的局部欧拉角，单位为度；gameObject或Actor不存在时返回nil。欧拉角由底层四元数转换，数值表达不保证与设置时相同。 |
| [SetRotationEuler](pages/cmpapis/entity.md#transform-setrotationeuler) | 侧栏 | 设置局部旋转 | x: Mini.Rotation 相对父节点的局部欧拉角，含数值x、y、z，单位为度；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，Lua不限制角度范围。<br>y: number&#124;nil y轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。<br>z: number&#124;nil z轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。 | 未声明。 |
| [GetWorldRotationEuler](pages/cmpapis/entity.md#transform-getworldrotationeuler) | 侧栏 | 获取世界旋转 | 无 | result: Mini.Rotation 返回含x、y、z的Mini.Vec3，表示世界欧拉角，单位为度；gameObject或Actor不存在时返回nil。欧拉角由底层四元数转换，数值表达不保证与设置时相同。 |
| [SetWorldRotationEuler](pages/cmpapis/entity.md#transform-setworldrotationeuler) | 侧栏 | 设置世界旋转 | x: Mini.Rotation 世界欧拉角，含数值x、y、z，单位为度；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，Lua不限制角度范围。<br>y: number&#124;nil y轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。<br>z: number&#124;nil z轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。 | 未声明。 |
| [GetRotation](pages/cmpapis/entity.md#transform-getrotation) | 侧栏 | 读取对象Actor相对父节点的局部旋转四元数 | 无 | result: userdata&#124;nil rotation Rainbow.Quaternionf四元数，分量无角度单位；gameObject或Actor不存在时为nil。 |
| [SetRotation](pages/cmpapis/entity.md#transform-setrotation) | 侧栏 | 设置局部旋转四元数 | x: Mini.Number 四元数x分量，或含x、y、z、w的Rainbow.Quaternionf；分量无单位，无默认值。<br>y: Mini.Number 四元数y分量；单userdata调用时省略，四数值调用时必须提供。<br>z: Mini.Number 四元数z分量；单userdata调用时省略，四数值调用时必须提供。<br>w: Mini.Number 四元数w分量；单userdata调用时省略，四数值调用时必须提供。 | 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。 |
| [GetWorldRotation](pages/cmpapis/entity.md#transform-getworldrotation) | 侧栏 | 读取对象Actor的世界旋转四元数 | 无 | result: userdata&#124;nil rotation Rainbow.Quaternionf四元数，分量无角度单位；gameObject或Actor不存在时为nil。 |
| [SetWorldRotation](pages/cmpapis/entity.md#transform-setworldrotation) | 侧栏 | 设置世界旋转四元数 | x: Mini.Number 四元数x分量，或含x、y、z、w的Rainbow.Quaternionf；分量无单位，无默认值。<br>y: Mini.Number 四元数y分量；单userdata调用时省略，四数值调用时必须提供。<br>z: Mini.Number 四元数z分量；单userdata调用时省略，四数值调用时必须提供。<br>w: Mini.Number 四元数w分量；单userdata调用时省略，四数值调用时必须提供。 | 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [position](pages/cmpapis/entity.md#transform-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(0,0,0) | 位置；对象Actor相对父节点的局部位置（格），含x、y、z；底层100单位为1格。读取实时位置，写入有效向量后请求实体动作同步；无Actor时不生效，本属性不单独保存或重置。；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| [scale](pages/cmpapis/entity.md#transform-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(1,1,1) | 缩放；对象Actor相对父节点的三轴缩放倍率，1为原尺寸。读取实时缩放，写入各轴至少0.01并更新自动平铺及实体动作同步；面板0.1～999，直接脚本设置无此上限，本属性不单独保存或重置。；配置范围：{x=0.1,y=0.1,z=0.1}～{x=999,y=999,z=999} |
| [rotation](pages/cmpapis/entity.md#transform-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(0,0,0) | 旋转；对象Actor相对父节点的欧拉角（度），含x、y、z。读取由底层四元数换算，写入有效向量后请求实体动作同步，Lua不限制角度范围；本属性不单独保存或重置。 |

<a id="cmp-uibillboard"></a>

## UIBillboard — 显示板组件接口 UIBillboard

来源：[实体对象组件接口](pages/cmpapis/entity.md#component-uibillboard)（侧栏）、[生物对象组件接口](pages/cmpapis/mob.md#component-uibillboard)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-uibillboard)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetVisible](pages/cmpapis/entity.md#uibillboard-setvisible) | 侧栏 | 设置显示状态 | visible: Mini.Bool 是否显示，true显示、false隐藏。 | result: Mini.Bool 参数为 boolean 并写入 defaultVisible 时返回 true；否则返回 false。 |
| [IsVisible](pages/cmpapis/entity.md#uibillboard-isvisible) | 侧栏 | 是否可见 | 无 | result: Mini.Bool defaultVisible 不为 false 且未被编辑器隐藏时返回 true，否则返回 false。 |
| [GetType](pages/cmpapis/entity.md#uibillboard-gettype) | 侧栏 | 获取显示板类型 | 无 | result: Mini.Number 原样返回 contentType；正常枚举为 0 图片、1 文字、2 进度条、3 自定义界面。 |
| [GetInterface](pages/cmpapis/entity.md#uibillboard-getinterface) | 侧栏 | 获取显示板界面 | 无 | result: Mini.String contentType 为 Interface（3）且 uiProjectId 为非空字符串时返回该字符串；其他情况返回 nil。 |
| [SetWidth](pages/cmpapis/entity.md#uibillboard-setwidth) | 侧栏 | 设置宽度 | state: Mini.Number 宽度（米），0～200，超范围截断。 | result: Mini.Bool 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。 |
| [SetHeight](pages/cmpapis/entity.md#uibillboard-setheight) | 侧栏 | 设置高度 | state: Mini.Number 高度（米），0～200，超范围截断。 | result: Mini.Bool 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。 |
| [SetBackgroundOpacity](pages/cmpapis/entity.md#uibillboard-setbackgroundopacity) | 侧栏 | 设置底板不透明度 | state: Mini.Number 底板不透明度（%），0～100，超范围截断。 | result: Mini.Bool 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。 |
| [SetOverallOpacity](pages/cmpapis/entity.md#uibillboard-setoverallopacity) | 侧栏 | 设置整体不透明度 | state: Mini.Number 整体不透明度（%），0～100，超范围截断。 | result: Mini.Bool 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。 |
| [SmoothChangeAttr](pages/cmpapis/entity.md#uibillboard-smoothchangeattr) | 侧栏 | 平滑改变显示板属性 | property: Mini.Number 属性：11底板不透明度、12整体不透明度、13发光。<br>time: Mini.Number 动画时长（秒），小于等于0时立即应用。<br>ptype: Mini.Number 1增加、2减少，其他有效数值设为目标。<br>value: Mini.Number 变化量或目标值；不透明度0～100，发光0～2。 | result: Mini.Bool 参数或属性不支持、发光模式不符时返回 false；无 Host 时记录目标后返回 true；已有 Host 时返回动画调用结果或 false。动画调用前已写入目标，false 不保证属性未改变。 |
| [SetLight](pages/cmpapis/entity.md#uibillboard-setlight) | 侧栏 | 设置发光强度 | state: Mini.Number 发光强度，0～2，仅自发光模式有效。 | result: Mini.Bool 参数为 number 且为自发光模式时写入属性并返回 true；参数类型错误或非自发光模式返回 false。 |
| [SetDisplayDistance](pages/cmpapis/entity.md#uibillboard-setdisplaydistance) | 侧栏 | 设置显示距离 | state: Mini.Number 显示距离上限（米），1～64，超范围截断。 | result: Mini.Bool 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。 |
| [SetBackgroundColor](pages/cmpapis/entity.md#uibillboard-setbackgroundcolor) | 侧栏 | 设置底板颜色 | value: Mini.Number RGB/ARGB颜色数值（0～0xFFFFFFFF）。 | result: Mini.Bool 数值在允许范围内并转换、写入属性时返回 true；非 number 或范围外返回 false。 |
| [SetOverallColor](pages/cmpapis/entity.md#uibillboard-setoverallcolor) | 侧栏 | 设置整体颜色 | value: Mini.Number RGB/ARGB颜色数值（0～0xFFFFFFFF）。 | result: Mini.Bool 数值在允许范围内并转换、写入属性时返回 true；非 number 或范围外返回 false。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [commonTitle](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 全局公共显示设置（全部通用） |
| [defaultVisible](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Bool | 读写 | true | 默认显示；显示板默认显示开关，默认true；已启动时写入请求刷新逻辑显隐。最终可见还受编辑器隐藏、宿主显隐、显示距离和面板就绪状态限制。 |
| [width](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Number | 读写 | 2 | 宽；显示板物理宽度（米），默认2，面板范围0～200；已启动时写入请求刷新尺寸，提交Host时换算并四舍五入为厘米，最少1厘米、最多200米。直接写属性不按面板范围截断保存值。；配置范围：0～200 |
| [height](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Number | 读写 | 2 | 高；显示板物理高度（米），默认2，面板范围0～200；已启动时写入请求刷新尺寸，提交Host时换算并四舍五入为厘米，最少1厘米、最多200米。直接写属性不按面板范围截断保存值。；配置范围：0～200 |
| [backgroundColor](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Color | 读写 | Mini.Color(128,128,128,255) | 底板颜色；公共底板颜色，Mini.Color的RGBA分量通常为0～255，默认128/128/128/255；四类内容通用，已启动时写入请求刷新，底板不透明度另由backgroundOpacity控制。 |
| [overallColor](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Color | 读写 | Mini.Color(255,255,255,255) | 整体颜色；整体颜色，Mini.Color的RGBA分量通常为0～255，默认不透明白色；四类内容通用，已启动时写入请求刷新，整体不透明度另由overallOpacity控制。 |
| [backgroundOpacity](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Number | 读写 | 100 | 底板不透明度；公共底板不透明度（%），0透明、100不透明，默认100；四类内容通用，已启动时写入请求刷新。面板和SetBackgroundOpacity限制0～100，直接属性写入不在此截断。；配置范围：0～100 |
| [overallOpacity](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Number | 读写 | 100 | 整体不透明度；显示板整体不透明度（%），0透明、100不透明，默认100；四类内容通用，已启动时写入请求刷新。面板和SetOverallOpacity限制0～100，直接属性写入不在此截断。；配置范围：0～100 |
| [emissionIntensity](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Number | 读写 | 1 | 发光强度；自发光强度，无量纲，默认1，面板范围0～2；lightMode为1时影响发光，已启动时写入请求刷新。SetLight仅在自发光模式接受并截断0～2，直接属性写入不在此截断。；配置范围：0～2 |
| [displayDistance](pages/cmpapis/entity.md#uibillboard-properties) | 侧栏 | Mini.Number | 读写 | 30 | 显示距离上限；显示距离上限（米），默认30，面板及SetDisplayDistance范围1～64；已启动时写入请求更新Host距离，换算为厘米。直接属性值小于等于0时底层按不限处理，不在此按面板范围截断。；配置范围：1～64 |

<a id="cmp-citygen"></a>

## CityGen — 城市生成组件接口 CityGen

来源：[世界对象组件接口](pages/cmpapis/world.md#component-citygen)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [FindCity](pages/cmpapis/world.md#citygen-findcity) | 侧栏 | 查找城镇 | uin: Mini.Player 玩家数值Uin，不接受玩家对象。<br>range: Mini.Number 搜索范围，单位格，须大于0。 | result: Mini.Bool true表示底层已受理搜索，或世界不支持查找而已发送未找到提示，不表示找到了城镇。参数无效、无玩家/世界/城镇管理器、远端世界或所需区块提供器缺失时返回false。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [isTpBack](pages/cmpapis/world.md#citygen-properties) | 侧栏 | Mini.Bool | 读写 | false | 转编辑后返回出生点；此组件只在随机地形生效，若在编辑模式下走过的地形不会再刷新城镇。\n打开此开关后，运行转编辑后返回出生点 |

<a id="cmp-worldrulebackpackplatformtab"></a>

## WorldRuleBackPackPlatformTab — 背包展示平台道具仓库组件接口 WorldRuleBackPackPlatformTab

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldrulebackpackplatformtab)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [backPackPlatformTab](pages/cmpapis/world.md#worldrulebackpackplatformtab-properties) | 侧栏 | Mini.Bool | 读写 | false | 背包展示平台道具仓库；开启选项后玩家背包上会新增一个“道具仓库”的背包页签，里面会有道具仓库、图鉴仓库还有蓝图仓库共三个页签。 - 道具仓库支持提取玩家账户下的平台道具，如活动获得的烟花、密码箱、生物蛋等。 - 图鉴仓库展示玩家当前已解锁和未解锁的图鉴列表。 道具和蓝图需要你允许后才能提取和复印，否则只能查阅。 |
| [backPackWithdrawToBackpack](pages/cmpapis/world.md#worldrulebackpackplatformtab-properties) | 侧栏 | Mini.Bool | 读写 | false | 可提取仓库道具到背包 |
| [blueprintCopy](pages/cmpapis/world.md#worldrulebackpackplatformtab-properties) | 侧栏 | Mini.Bool | 读写 | false | 可从蓝图背包复印蓝图 |

<a id="cmp-worldrulebasesetting"></a>

## WorldRuleBaseSetting — 基础环境组件接口 WorldRuleBaseSetting

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldrulebasesetting)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [curTime](pages/cmpapis/world.md#worldrulebasesetting-properties) | 侧栏 | Mini.Number | 读写 | 8 | 当前时间；配置范围：0～23 |
| [timeLocked](pages/cmpapis/world.md#worldrulebasesetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 时间锁定 |
| [timeSpeed](pages/cmpapis/world.md#worldrulebasesetting-properties) | 侧栏 | Mini.Number | 读写 | 1 | 时间流逝倍数；配置范围：1～100 |
| [weather](pages/cmpapis/world.md#worldrulebasesetting-properties) | 侧栏 | WorldRuleBaseSetting.WeatherType | 读写 | WorldRuleBaseSetting.WeatherType.Sunny | 天气 |
| [isCreateSnow](pages/cmpapis/world.md#worldrulebasesetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 是否生成雪块 |
| [gravity](pages/cmpapis/world.md#worldrulebasesetting-properties) | 侧栏 | Mini.Number | 读写 | 1 | 重力倍数；配置范围：0.1～10 |
| [temperature](pages/cmpapis/world.md#worldrulebasesetting-properties) | 侧栏 | Mini.Bool | 读写 | false | 温度系统 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [WorldRuleBaseSetting.WeatherType](pages/cmpapis/world.md#worldrulebasesetting-enum-worldrulebasesetting-weathertype) | 侧栏 | WorldRuleBaseSetting.WeatherType.Random 随机天气<br>WorldRuleBaseSetting.WeatherType.Sunny 晴天<br>WorldRuleBaseSetting.WeatherType.Rainy 雨天<br>WorldRuleBaseSetting.WeatherType.Thunderstorm 雷暴<br>WorldRuleBaseSetting.WeatherType.Bad 恶劣天气<br>WorldRuleBaseSetting.WeatherType.Snowy 下雪<br>WorldRuleBaseSetting.WeatherType.Sandstorm 沙尘暴<br>WorldRuleBaseSetting.WeatherType.Rainstorm 暴风雨<br>WorldRuleBaseSetting.WeatherType.Snowstorm 暴风雪<br>WorldRuleBaseSetting.WeatherType.Aurora 极光天<br>WorldRuleBaseSetting.WeatherType.VoidFog 虚空浓雾 |

<a id="cmp-worldrulecamerasetting"></a>

## WorldRuleCameraSetting — 相机设置组件接口 WorldRuleCameraSetting

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldrulecamerasetting)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [noCheckPointsJumping](pages/cmpapis/world.md#worldrulecamerasetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 禁止跳转打卡点 |
| [nocameraMoving](pages/cmpapis/world.md#worldrulecamerasetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 禁止玩法自由移动模式；开启后,将禁止在玩法运行中使用相机视角中的“自由”视角 |
| [noCameraMovingEdit](pages/cmpapis/world.md#worldrulecamerasetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 禁止玩法创建、编辑运镜；开启后,将禁止在玩法运行中创建和编辑相机的运镜 |

<a id="cmp-worldrulecloudsetting"></a>

## WorldRuleCloudSetting — 云服设定组件接口 WorldRuleCloudSetting

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldrulecloudsetting)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [gameMode](pages/cmpapis/world.md#worldrulecloudsetting-properties) | 侧栏 | WorldRuleCloudSetting.GameModeType | 读写 | WorldRuleCloudSetting.GameModeType.Custom | 游戏类型；此项配置仅发布为游戏时生效 |
| [singlePlay](pages/cmpapis/world.md#worldrulecloudsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 允许单人模式游玩；详情页展示单人游戏入口，单人模式数据与云服数据不互通 |
| [privateCloud](pages/cmpapis/world.md#worldrulecloudsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 允许创建私人云服；允许玩家通过使用私人云服房间券来创建私人云服房间。私人云服房间数据与公共云服房间数据互通 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [WorldRuleCloudSetting.GameModeType](pages/cmpapis/world.md#worldrulecloudsetting-enum-worldrulecloudsetting-gamemodetype) | 侧栏 | WorldRuleCloudSetting.GameModeType.Custom 普通游戏<br>WorldRuleCloudSetting.GameModeType.Cloud 云服游戏 |

<a id="cmp-worldrulephysicalsetting"></a>

## WorldRulePhysicalSetting — 物理设定组件接口 WorldRulePhysicalSetting

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldrulephysicalsetting)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [playerCollision](pages/cmpapis/world.md#worldrulephysicalsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 玩家间碰撞 |

<a id="cmp-worldruleskybox"></a>

## WorldRuleSkybox — 天空盒组件接口 WorldRuleSkybox

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldruleskybox)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [skybox](pages/cmpapis/world.md#worldruleskybox-properties) | 侧栏 | Mini.SkyBox | 读写 | 未声明 | 环境设置 |
| [filter](pages/cmpapis/world.md#worldruleskybox-properties) | 侧栏 | Mini.SkyBoxFilter | 读写 | 未声明 | 滤镜设置 |

<a id="cmp-worldrulesound"></a>

## WorldRuleSound — 声音组件接口 WorldRuleSound

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldrulesound)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [backgroundMusic](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | WorldRuleSound.backgroundMusicType | 读写 | WorldRuleSound.backgroundMusicType.Default | 背景音乐 |
| [soundEffect](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | Mini.GroupView | 读写 | true | 音效 |
| [stepSound](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | Mini.Bool | 读写 | true | 玩家脚步 |
| [hurtSound](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | Mini.Bool | 读写 | true | 玩家受击 |
| [mobSound](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | Mini.Bool | 读写 | true | 生物 |
| [musicPlayer](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | Mini.Bool | 读写 | false | 音乐播放器 |
| [spaceVoice](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | Mini.Bool | 读写 | false | 空间语音；开启后，地图语音走空间音频的配置。玩家的语音会根据配置距离进行衰减。 |
| [attenuationGrid](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | Mini.Number | 读写 | 10 | 从某格开始衰减；玩家可以在你设定的方块格数内听到他人语音，超过格数后开始衰减。；配置范围：1～100 |
| [attenuationRatio](pages/cmpapis/world.md#worldrulesound-properties) | 侧栏 | WorldRuleSound.ratioPec | 读写 | WorldRuleSound.ratioPec.pec10 | 每格衰减比例；玩家在你设定的方块格数内外语音会开始衰减，衰减比例由读此配置。 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [WorldRuleSound.backgroundMusicType](pages/cmpapis/world.md#worldrulesound-enum-worldrulesound-backgroundmusictype) | 侧栏 | WorldRuleSound.backgroundMusicType.Default 默认音乐<br>WorldRuleSound.backgroundMusicType.Speed 加速世界<br>WorldRuleSound.backgroundMusicType.Clever 古灵精怪<br>WorldRuleSound.backgroundMusicType.Chinese 中国风<br>WorldRuleSound.backgroundMusicType.Fight 战斗<br>WorldRuleSound.backgroundMusicType.Lonely 孤独上帝<br>WorldRuleSound.backgroundMusicType.Decrypt 解密氛围<br>WorldRuleSound.backgroundMusicType.Explode 爆炸<br>WorldRuleSound.backgroundMusicType.Soccer 足球场<br>WorldRuleSound.backgroundMusicType.None 无音乐 |
| [WorldRuleSound.ratioPec](pages/cmpapis/world.md#worldrulesound-enum-worldrulesound-ratiopec) | 侧栏 | WorldRuleSound.ratioPec.pec1 1%<br>WorldRuleSound.ratioPec.pec5 5%<br>WorldRuleSound.ratioPec.pec10 10%<br>WorldRuleSound.ratioPec.pec25 25%<br>WorldRuleSound.ratioPec.pec50 50%<br>WorldRuleSound.ratioPec.pec100 100% |

<a id="cmp-worldrulespecialsetting"></a>

## WorldRuleSpecialSetting — 特殊设定组件接口 WorldRuleSpecialSetting

来源：[世界对象组件接口](pages/cmpapis/world.md#component-worldrulespecialsetting)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [playerWeaponSkin](pages/cmpapis/world.md#worldrulespecialsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 武器皮肤加成 |
| [playerRoleSpecial](pages/cmpapis/world.md#worldrulespecialsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 允许特长生效 |
| [voidNight](pages/cmpapis/world.md#worldrulespecialsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 虚空之夜 |
| [callRider](pages/cmpapis/world.md#worldrulespecialsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 坐骑宠物 |
| [adventureTaskSwitch](pages/cmpapis/world.md#worldrulespecialsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 冒险任务；仅对冒险模式生效 |
| [technologyTree](pages/cmpapis/world.md#worldrulespecialsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 科技树；仅对冒险模式生效 |

<a id="cmp-planetbaseenvsetting"></a>

## PlanetBaseEnvSetting — 星球基础环境组件接口 PlanetBaseEnvSetting

来源：[星球组件接口](pages/cmpapis/planet.md#component-planetbaseenvsetting)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetGravity](pages/cmpapis/planet.md#planetbaseenvsetting-setgravity) | 侧栏 | 设置重力 | value: Mini.Number 重力倍率，必填；有效值大于等于0。 | result: Mini.Bool number参数且存在World.SetGravityFactor时返回true，仅表示已调用底层；参数类型错误或依赖缺失返回false。World缺失时数值仍已保存，负值被底层拒绝时也可能返回true。 |
| [GetGravity](pages/cmpapis/planet.md#planetbaseenvsetting-getgravity) | 侧栏 | 获取重力 | 无 | result: Mini.Number 返回组件gravity数值，默认0.6；可能与World最终采用的重力不同，例如之前写入被底层拒绝或覆盖受来源优先级限制。 |
| [SetGroupWeather](pages/cmpapis/planet.md#planetbaseenvsetting-setgroupweather) | 侧栏 | 设置天气组天气 | groupid: Mini.Number 天气组ID，见WeatherGroup（0～9）。<br>weatherid: Mini.Number 天气ID，见WeatherType（0～11），0为随机天气。 | result: Mini.Bool 参数为number、天气非负且存在所需World接口时返回true；参数无效或无World返回false。true不确认天气组存在或切换结果；0组无World时也已保存weather属性。 |
| [GetGroupWeather](pages/cmpapis/planet.md#planetbaseenvsetting-getgroupweather) | 侧栏 | 获取天气组天气 | groupid: Mini.Number 天气组ID，见WeatherGroup（0～9）。 | result: Mini.Number 0组返回组件weather（默认0随机）；其他组返回World查询结果，缺少环境或指定组不存在时底层回退1晴天；参数非number或非0组无World时返回nil。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [weather](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | PlanetBaseEnvSetting.WeatherType | 读写 | PlanetBaseEnvSetting.WeatherType.ShineAndRain | 天气；星球全局天气规则，0随机、1晴天至11虚空浓雾，见WeatherType。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需SetGroupWeather(0, 值)或重新应用。 |
| [gravity](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Number | 读写 | 0.6 | 重力；星球重力倍率，无量纲，默认0.6；面板范围0.1～10。启动或切运行模式时应用；直接写属性不更新World，SetGravity不按面板范围截断且底层拒绝负值。；配置范围：0.1～10 |
| [tempSystem](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 温度；是否启用所属World的温度系统，默认true。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需重新应用或调用组件SetTemperature。 |
| [waterPressure](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 水压；是否启用所属World的水压效果，默认true。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需重新应用或调用组件SetWaterPressureEnabled。 |
| [waterPressureCoefficient](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Number | 读写 | -1 | 水压系数；水压系数，默认-1；底层仅接受大于0的整数，非正值不覆盖World已有系数。面板范围-1～999999，直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |
| [oxygen](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Bool | 读写 | true | 氧气；是否启用所属World的氧气效果，默认true。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需重新应用或调用组件SetOxygen。 |
| [oxygenConsumeScale](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Number | 读写 | -1 | 氧气消耗倍率；氧气消耗倍率，无量纲，默认-1；底层忽略负值并保留World已有倍率，0表示零消耗倍率。直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |
| [oxygenDamageScale](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Number | 读写 | -1 | 氧气伤害倍率；氧气伤害倍率，无量纲，默认-1；底层忽略负值并保留World已有倍率，0表示零伤害倍率。直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |
| [oxygenSafeAreaRadius](pages/cmpapis/planet.md#planetbaseenvsetting-properties) | 侧栏 | Mini.Number | 读写 | -1 | 氧气安全区半径；氧气安全区半径（格），默认-1；底层整数接口忽略负值，保留World已有半径。直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [PlanetBaseEnvSetting.WeatherType](pages/cmpapis/planet.md#planetbaseenvsetting-enum-planetbaseenvsetting-weathertype) | 侧栏 | PlanetBaseEnvSetting.WeatherType.ShineAndRain 随机天气<br>PlanetBaseEnvSetting.WeatherType.Shine 晴天<br>PlanetBaseEnvSetting.WeatherType.Rain 雨天<br>PlanetBaseEnvSetting.WeatherType.Thunder 雷暴<br>PlanetBaseEnvSetting.WeatherType.Bad 恶劣天气<br>PlanetBaseEnvSetting.WeatherType.Snow 雪天<br>PlanetBaseEnvSetting.WeatherType.Sandduststorm 沙尘暴<br>PlanetBaseEnvSetting.WeatherType.Tempest 暴风雨<br>PlanetBaseEnvSetting.WeatherType.Blizzard 暴风雪<br>PlanetBaseEnvSetting.WeatherType.MeteorShower 流星雨<br>PlanetBaseEnvSetting.WeatherType.Aurora 极光天<br>PlanetBaseEnvSetting.WeatherType.VoidFog 虚空浓雾 |

<a id="cmp-planetenvironmentsetting"></a>

## PlanetEnvironmentSetting — 星球环境组件接口 PlanetEnvironmentSetting

来源：[星球组件接口](pages/cmpapis/planet.md#component-planetenvironmentsetting)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetSkybox](pages/cmpapis/planet.md#planetenvironmentsetting-setskybox) | 侧栏 | 设置天空盒模板 | value: Mini.SkyBox 天空盒模板索引或环境资源ID，必填。<br>forceRefresh: boolean&#124;nil 内部或直接脚本调用可选；true强制刷新同模板，省略时仅模板变化才刷新，触发器不提供此槽。 | result: Mini.Bool 参数是number或string并写入属性后返回true，非当前星球或无World也为true；其他类型返回false。true不表示模板有效、资源加载成功或渲染完成。 |
| [SetSkyBoxMap](pages/cmpapis/planet.md#planetenvironmentsetting-setskyboxmap) | 侧栏 | 设置天空盒贴图 | itype: Mini.Number 贴图类型：1天空、2太阳、3月亮。<br>value: Mini.String 图片资源编码（类型_ID等），兼容数值图片ID。 | result: Mini.Bool 贴图类型通过范围校验且图片为string或number，保存后返回true；校验失败返回false。非当前星球、接口缺失、空字符串或资源解析/加载失败仍可能为true。 |
| [SetSkyBoxColor](pages/cmpapis/planet.md#planetenvironmentsetting-setskyboxcolor) | 侧栏 | 设置天空盒颜色 | timeNode: Mini.Number 小时节点0/4/6/8/12/16/18/20/24，>24为全部。<br>itype: Mini.Number 颜色类型，见SkyboxColor（1～12）。<br>value: Mini.Color Mini.Color，RGB通常0～255、a默认255；兼容0xRRGGBB。 | result: Mini.Bool 参数通过校验并保存覆盖配置返回true；校验不通过返回false。非当前星球、环境接口缺失或时间节点无效仍可能返回true，不代表已显示。 颜色无法解析时返回false；传入不可索引的错误类型可能抛Lua错误，不能当作false分支。 |
| [SetSkyBoxAttr](pages/cmpapis/planet.md#planetenvironmentsetting-setskyboxattr) | 侧栏 | 设置天空盒属性 | timeNode: Mini.Number 小时节点0/4/6/8/12/16/18/20/24，>24为全部。<br>itype: Mini.Number 属性类型，见SkyboxAttr（1～14）；9模板仅保存。<br>value: Mini.Number 属性值；10水透明度0透明/100不透明，11水镜面度用百分值。 | result: Mini.Bool 参数通过校验并保存覆盖配置返回true；校验不通过返回false。非当前星球、环境接口缺失或时间节点无效仍可能返回true，不代表已显示。 属性9虽被保存但下游无执行分支。 |
| [SetSkyBoxAttrWithNoTime](pages/cmpapis/planet.md#planetenvironmentsetting-setskyboxattrwithnotime) | 侧栏 | 设置天空盒属性(不带时间) | itype: Mini.Number 1整体金属度、2整体粗糙度（SkyboxAttrNoTime）。<br>value: Mini.Number 材质强度标量，可传数值或数值字符串。 | result: Mini.Bool 类型/范围校验与数值转换通过并保存后返回true，失败返回false；非当前星球或环境接口缺失时仍返回true，不确认全局材质已更新。 |
| [SetSkyBoxSwitch](pages/cmpapis/planet.md#planetenvironmentsetting-setskyboxswitch) | 侧栏 | 设置天空盒开关 | timeNode: Mini.Number 小时节点0/4/6/8/12/16/18/20/24，>24为全部。<br>itype: Mini.Number 雾开关类型，SkyboxSwitch.Fogenable（1）。<br>value: Mini.Bool true开雾，false关雾。 | result: Mini.Bool 参数通过校验并保存覆盖配置返回true；校验不通过返回false。非当前星球、环境接口缺失或时间节点无效仍可能返回true，不代表已显示。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [skybox](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.SkyBox | 读写 | 0 | 环境 |
| [filter](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.SkyBoxFilter | 读写 | 0 | 滤镜 |
| [lockEnvTime](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.Bool | 读写 | false | 固定星球环境；是否锁定本星球的环境时间，默认false；启用时使用envTime。直接写属性不刷新全局环境，需重新应用或调用组件SetLockEnvTime。 |
| [envTime](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.Number | 读写 | 16 | 固定环境时间；锁定环境时间（小时），默认16，面板范围0～23，仅lockEnvTime为true时用于锁定。直接写属性仅保存；组件SetEnvTime向下取整并请求应用，未按面板范围截断。；配置范围：0～23 |
| [skyboxMaps](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) |  |
| [skyboxColors](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) |  |
| [skyboxAttrs](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) |  |
| [skyboxAttrsNoTime](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) |  |
| [skyboxSwitches](pages/cmpapis/planet.md#planetenvironmentsetting-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) |  |

<a id="cmp-planetrule"></a>

## PlanetRule — 星球规则组件接口 PlanetRule

来源：[星球组件接口](pages/cmpapis/planet.md#component-planetrule)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetVoidNightEnabled](pages/cmpapis/planet.md#planetrule-setvoidnightenabled) | 侧栏 | 设置虚空之夜 | value: Mini.Bool true允许虚空之夜，false禁止；必填。 | result: Mini.Bool boolean参数且存在World时调用设置并返回true；类型错误或无World时返回nil，无World但类型有效时仍会保存组件开关。 |
| [GetVoidNightEnabled](pages/cmpapis/planet.md#planetrule-getvoidnightenabled) | 侧栏 | 获取虚空之夜 | 无 | result: Mini.Bool 属性恰为false时返回false，其他值（含nil）返回true；组件默认true。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [voidNightEnabled](pages/cmpapis/planet.md#planetrule-properties) | 侧栏 | Mini.Bool | 读写 | true | 虚空之夜；星球是否允许虚空之夜，默认true；这是后续天气逻辑读取的许可，不表示当前天气。启动或切运行模式时写入World，直接写属性仅保存，需SetVoidNightEnabled或重新应用。 |

<a id="cmp-planetsoundsetting"></a>

## PlanetSoundSetting — 星球声音组件接口 PlanetSoundSetting

来源：[星球组件接口](pages/cmpapis/planet.md#component-planetsoundsetting)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetBackgroundMusic](pages/cmpapis/planet.md#planetsoundsetting-setbackgroundmusic) | 侧栏 | 设置背景音乐 | value: Mini.Sound 声音ID；nil、0、-1002、空串及其他类型按地图音乐规则回退。 | 未声明。 |
| [GetBackgroundMusic](pages/cmpapis/planet.md#planetsoundsetting-getbackgroundmusic) | 侧栏 | 获取背景音乐 | 无 | result: Mini.Sound 返回保存的music值，默认数值35443；无World的设置调用不会更新它，直接脚本写入其他类型也会原样返回。该值不能证明已成功播放。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [music](pages/cmpapis/planet.md#planetsoundsetting-properties) | 侧栏 | Mini.Sound | 读写 | 35443 | 背景音乐；星球背景音乐标识，默认35443。启动或切运行模式且主玩家在本星球时请求播放；直接写属性仅保存，需SetBackgroundMusic或重新应用。0、-1002、空串回退地图默认音乐。 |

<a id="cmp-basestate"></a>

## BaseState — 基础状态组件接口 BaseState

来源：[生物对象组件接口](pages/cmpapis/mob.md#component-basestate)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-basestate)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetAbilityGroupState](pages/cmpapis/mob.md#basestate-setabilitygroupstate) | 侧栏 | 设置能力组开关 | abilityGroupId: Mini.Number 能力组ID，见EDefaultAbilityGroupID（0～3）。<br>bOpen: Mini.Bool true启用能力组，false禁用。 | result: boolean&#124;nil 调用底层设置后返回true；没有生物对象或编辑预制体时返回nil。true不验证能力激活或同步结果；现有元数据未声明返回类型。 |
| [GetAbilityGroupState](pages/cmpapis/mob.md#basestate-getabilitygroupstate) | 侧栏 | 获取能力组开关 | abilityGroupId: Mini.Number 能力组ID，见EDefaultAbilityGroupID（0～3）。 | result: Mini.Bool 返回组开关boolean；没有生物对象时返回false；编辑预制体时返回nil；越界组ID会触发底层断言，断言禁用时返回false。 |
| [SetAbilityState](pages/cmpapis/mob.md#basestate-setabilitystate) | 侧栏 | 设置能力开关 | abilityId: Mini.Number 能力ID，见EDefaultAbilityID（0～40）。<br>bOpen: Mini.Bool true启用能力，false禁用。 | result: boolean&#124;nil 调用底层设置后返回true；没有生物对象或编辑预制体时返回nil。true不表示能力已激活或同步完成；现有元数据未声明返回类型。 |
| [GetAbilityState](pages/cmpapis/mob.md#basestate-getabilitystate) | 侧栏 | 获取能力开关 | abilityId: Mini.Number 能力ID，见EDefaultAbilityID（0～40）。 | result: Mini.Bool 返回能力开关boolean；没有生物对象时返回false；编辑预制体时返回nil；越界能力ID会触发底层断言，断言禁用时返回false。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [moveGroup](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.Bool | 读写 | true | 移动能力；读取或设置移动能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| [walkingAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 行走 |
| [flyingAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 飞行 |
| [swimmingAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 游泳 |
| [sneakingAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 潜行 |
| [sprintingAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 疾跑 |
| [jumpingAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 跳跃 |
| [blockGroup](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.Bool | 读写 | true | 方块能力；读取或设置方块交互能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| [interactionAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 交互方块 |
| [placeBlockAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 摆放方块 |
| [destroyBlocAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 破坏方块 |
| [itemGroup](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.Bool | 读写 | true | 道具能力；读取或设置道具能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| [useItemAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 使用道具 |
| [pickItemAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 拾取道具 |
| [dropItemAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 丢弃道具 |
| [battleGroup](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.Bool | 读写 | true | 战斗能力；读取或设置战斗能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| [normalAttackAbility](pages/cmpapis/mob.md#basestate-properties) | 侧栏 | Mini.CustomData | 读写 | 未声明 | 普通攻击 |

<a id="cmp-collider"></a>

## Collider — 碰撞组件接口 Collider

来源：[生物对象组件接口](pages/cmpapis/mob.md#component-collider)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-collider)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [physicsType](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Collider.ColliderType | 读写 | Collider.ColliderType.Controller | 物理类型；基础物理：冒险原版物理碰撞，不受实体碰撞。\n角色控制器：会受到静态实体的碰撞。\n动态刚体：会受到动态实体的碰撞。 |
| [physicShapeEnter](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 碰撞盒 |
| [nonePhysicShapeEnter](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 碰撞盒 |
| [physicColliderShape](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Collider.PhysicColliderShape | 读写 | Collider.PhysicColliderShape.Capsule | 碰撞盒 |
| [noPhysicColliderShape](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Collider.NoPhyscColliderShap | 读写 | Collider.NoPhyscColliderShap.Box | 碰撞盒 |
| [radius](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Mini.Number | 读写 | DEFAULT_VALUE.BOUND_RADIUS | 半径；配置范围：0～10 |
| [width](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Mini.Number | 读写 | DEFAULT_VALUE.BOUND_RADIUS | 底边边长；配置范围：0.1～100 |
| [height](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Mini.Number | 读写 | DEFAULT_VALUE.BOUND_HEGHT | 高度；配置范围：0.1～100 |
| [isUseGravity](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Mini.Bool | 读写 | true | 启用重力 |
| [isCanCollide](pages/cmpapis/mob.md#collider-properties) | 侧栏 | Mini.Bool | 读写 | true | 允许被推动 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [Collider.PhysicColliderShape](pages/cmpapis/mob.md#collider-enum-collider-physiccollidershape) | 侧栏 | Collider.PhysicColliderShape.Capsule 胶囊体 |
| [Collider.NoPhyscColliderShap](pages/cmpapis/mob.md#collider-enum-collider-nophysccollidershap) | 侧栏 | Collider.NoPhyscColliderShap.Box 立方体 |
| [Collider.ColliderType](pages/cmpapis/mob.md#collider-enum-collider-collidertype) | 侧栏 | Collider.ColliderType.Controller 角色控制器<br>Collider.ColliderType.Dynamic 动态刚体<br>Collider.ColliderType.None 基础物理 |

<a id="cmp-dropitem"></a>

## DropItem — 掉落组件接口 DropItem

来源：[生物对象组件接口](pages/cmpapis/mob.md#component-dropitem)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-dropitem)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [dropBagItem](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Bool | 读写 | false | 掉落背包道具 |
| [levelExp](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 0 | 掉落等级经验；配置范围：-1～500 |
| [dropExp](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 0 | 掉落经验；配置范围：-1～500 |
| [dropExpOdds](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 100 | 掉落星星经验概率；配置范围：-1～100 |
| [dropExpBallMin](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 1 | 经验球最小值；配置范围：0～100 |
| [dropExpBallMax](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 1 | 经验球最大值；配置范围：0～100 |
| [dropItems](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | 未声明 | 掉落物品 |
| [timedDropItems](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Bool | 读写 | false | 定时掉落 |
| [timedDropCondition](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | TimedDropConditionGroup | 读写 | TimedDropConditionGroup.None | 定时掉落条件 |
| [timedDropGroup](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | 未声明 | 掉落组 |
| [timedDropEffectPosition](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(0,0,0) | 特效偏移；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| [timedDropEffectScale](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 1 | 特效缩放；配置范围：0.01～10 |
| [timedDropEffectDuration](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 1 | 特效时长；配置范围：0.01～10 |
| [interactionDropItems](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Bool | 读写 | false | 交互产出 |
| [interactionItems](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | 未声明 | 交互道具 |
| [interactionDropType](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | InteractionDropType | 读写 | InteractionDropType.DropItem | 产出类型 |
| [interactionRecoverType](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | InteractionRecoverType | 读写 | InteractionRecoverType.RecoverOnAfterDrop | 恢复时间类型 |
| [interactionRecoverCD](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 10 | 产出冷却；配置范围：0～未设上限 |
| [interactionRecoverTime](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 10 | 恢复时间；配置范围：0～23 |
| [interactionRecoverCondition](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | InteractionRecoverCondition | 读写 | InteractionRecoverCondition.None | 产出恢复条件 |
| [interactionRecoverStrength](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 10 | 最小体力值百分比 |
| [interactionRecoverCount](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 1 | 产出恢复次数 |
| [interactionTime](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 10 | 交互产出时间 |
| [interactionDropGroup](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | 未声明 | 奖励组 |
| [interactionChangeItemGrop](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | 未声明 | 奖励组 |
| [interactionDropEffectPosition](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(0,0,0) | 特效偏移；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| [interactionDropEffectScale](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 1 | 特效缩放；配置范围：0.01～10 |
| [interactionDropEffectDuration](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Number | 读写 | 1 | 特效时长；配置范围：0.01～10 |
| [interactionDropSubModel](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.Bool | 读写 | false | 产出子模型 |
| [interactionDropSubModelNameForYes](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.String | 读写 | "" | 有产出子模型 |
| [interactionBubbleType](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | BubbleType | 读写 | BubbleType.ById | 有产出气泡类型 |
| [interactionBubbleId](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.String | 读写 | "" | ID |
| [interactionBubbleGroupId](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.String | 读写 | "" | 组ID |
| [noInteractionBubbleType](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | BubbleType | 读写 | BubbleType.ById | 无产出气泡类型 |
| [noInteractionBubbleId](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.String | 读写 | "" | ID |
| [noInteractionBubbleGroupId](pages/cmpapis/mob.md#dropitem-properties) | 侧栏 | Mini.String | 读写 | "" | 组ID |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [TimedDropConditionGroup](pages/cmpapis/mob.md#dropitem-enum-timeddropconditiongroup) | 侧栏；源码局部作用域，仅供查阅 | TimedDropConditionGroup.None 无<br>TimedDropConditionGroup.Strength 体力值 |
| [InteractionDropType](pages/cmpapis/mob.md#dropitem-enum-interactiondroptype) | 侧栏；源码局部作用域，仅供查阅 | InteractionDropType.DropItem 道具掉落<br>InteractionDropType.ChangeHandItem 替换道具 |
| [InteractionRecoverType](pages/cmpapis/mob.md#dropitem-enum-interactionrecovertype) | 侧栏；源码局部作用域，仅供查阅 | InteractionRecoverType.RecoverOnAfterDrop 产出冷却<br>InteractionRecoverType.RecoverOnTime 定时恢复 |
| [InteractionRecoverCondition](pages/cmpapis/mob.md#dropitem-enum-interactionrecovercondition) | 侧栏；源码局部作用域，仅供查阅 | InteractionRecoverCondition.None 无<br>InteractionRecoverCondition.Strength 体力值 |
| [BubbleType](pages/cmpapis/mob.md#dropitem-enum-bubbletype) | 侧栏；源码局部作用域，仅供查阅 | BubbleType.ById 气泡ID<br>BubbleType.ByIdGroup 气泡组ID |

<a id="cmp-fight"></a>

## Fight — 战斗组件接口 Fight

来源：[生物对象组件接口](pages/cmpapis/mob.md#component-fight)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-fight)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [team](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Fight.Team | 读写 | Fight.Team.Three | 队伍；无队伍与其他为敌对\n敌对生物与非生物队伍为敌对\n中立生物与其他为中立 |
| [viewDistance](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 100 | 视野范围；官方制作的AI组件里的卡片读取此参数，以此影响角色的寻敌范围；配置范围：0～64 |
| [attack](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 10 | 攻击力；配置范围：0～1200 |
| [attackElem](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 0 | 元素攻击；配置范围：0～1200 |
| [defPhysical](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 0 | 物理防御；配置范围：0～1200 |
| [defElem](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 0 | 元素防御；配置范围：0～1200 |
| [attackDistance](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 1 | 攻击距离；生物：官方制作的AI组件里的卡片读取此参数，以此影响生物的攻击距离。\n玩家：直接改变玩家的攻击距离。；配置范围：1～50 |
| [hurtSound](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Sound | 读写 | 0 | 受伤音效 |
| [deathSound](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Sound | 读写 | 0 | 死亡音效 |
| [attackSound](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Sound | 读写 | 0 | 攻击音效 |
| [repelResist](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 100 | 击退抗性；配置范围：0～10000 |
| [colliderShape](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Fight.ColliderShape | 读写 | Fight.ColliderShape.Box | 受击盒 |
| [width](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 1 | 底边边长；配置范围：0.1～100 |
| [height](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Number | 读写 | 1 | 高度；配置范围：0～100 |
| [boxCenter](pages/cmpapis/mob.md#fight-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(0,0,0) | 中心位置 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [Fight.Team](pages/cmpapis/mob.md#fight-enum-fight-team) | 侧栏 | Fight.Team.One 敌对生物<br>Fight.Team.Two 中立生物<br>Fight.Team.Three 无队伍<br>Fight.Team.Four 队伍1红<br>Fight.Team.Five 队伍2蓝<br>Fight.Team.Six 队伍3绿<br>Fight.Team.Seven 队伍4黄<br>Fight.Team.Eight 队伍5橙<br>Fight.Team.Nine 队伍6紫 |
| [Fight.ColliderShape](pages/cmpapis/mob.md#fight-enum-fight-collidershape) | 侧栏 | Fight.ColliderShape.Box 立方体 |

<a id="cmp-hp"></a>

## HP — 生命组件接口 HP

来源：[生物对象组件接口](pages/cmpapis/mob.md#component-hp)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-hp)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [hp](pages/cmpapis/mob.md#hp-properties) | 侧栏 | Mini.Number | 读写 | 100 | 当前血量；配置范围：未设下限～99999999 |
| [maxHp](pages/cmpapis/mob.md#hp-properties) | 侧栏 | Mini.Number | 读写 | 100 | 血量上限；配置范围：未设下限～99999999 |
| [recover](pages/cmpapis/mob.md#hp-properties) | 侧栏 | Mini.Number | 读写 | 0 | 每秒恢复；配置范围：未设下限～99999999 |

<a id="cmp-move"></a>

## Move — 移动组件接口 Move

来源：[生物对象组件接口](pages/cmpapis/mob.md#component-move)（侧栏）、[角色对象组件接口](pages/cmpapis/player.md#component-move)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [Jump](pages/cmpapis/mob.md#move-jump) | 侧栏 | 跳跃 | 无 | 未声明。 |
| [AppendSpeed](pages/cmpapis/mob.md#move-appendspeed) | 侧栏 | 给对象附加一个速度 | vx: Mini.Number 世界X方向附加运动量，旧制单位格/逻辑tick。<br>vy: Mini.Number 世界Y方向附加运动量，旧制格/逻辑tick，正值向上。<br>vz: Mini.Number 世界Z方向附加运动量，旧制单位格/逻辑tick。 | 未声明。 |
| [TryActorMoveToActor](pages/cmpapis/mob.md#move-tryactormovetoactor) | 侧栏 | 移动到目标对象处 | target: Mini.Number 目标对象数值标识，实际解释待确认。<br>speed: Mini.Number 移动速度，单位和有效范围待确认。 | 未声明。 |
| [TryActorMoveToPos](pages/cmpapis/mob.md#move-tryactormovetopos) | 侧栏 | 移动到目标位置 | x: Mini.Number 目标世界X坐标，单位格。<br>y: Mini.Number 目标世界Y坐标，单位格。<br>z: Mini.Number 目标世界Z坐标，单位格。<br>speed: Mini.Number 移动速度，单位和有效范围待确认。 | 未声明。 |
| [SetFaceDir](pages/cmpapis/mob.md#move-setfacedir) | 侧栏 | 设置对象朝向 | vx: Mini.Number 世界朝向向量X分量，无量纲。<br>vy: Mini.Number 世界朝向向量Y分量，无量纲，控制俯仰。<br>vz: Mini.Number 世界朝向向量Z分量；三分量应组成非零方向。 | 未声明。 |
| [GetFaceDir](pages/cmpapis/mob.md#move-getfacedir) | 侧栏 | 获取对象朝向 | 无 | result: Mini.Number 有actor时返回X、Y、Z三个方向分量；actor无移动组件时为0、0、0；没有actor时返回nil（无返回值）。元数据仅声明Mini.Number，完整三返回值见函数注释。 |
| [SetFaceYaw](pages/cmpapis/mob.md#move-setfaceyaw) | 侧栏 | 设置对象视角偏移角度 | yaw: Mini.Number 绝对水平朝向角，单位度。 | 未声明。 |
| [GetFaceYaw](pages/cmpapis/mob.md#move-getfaceyaw) | 侧栏 | 获取对象视角偏移角度 | 无 | result: Mini.Number 返回yaw角（度）；actor存在但没有移动组件时返回0；没有actor时返回nil。 |
| [TurnFaceYaw](pages/cmpapis/mob.md#move-turnfaceyaw) | 侧栏 | 转动对象横向偏移角度 | offset: Mini.Number 水平朝向增量，单位度，可正可负。 | 未声明。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [walkSpeed](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0 | 行走速度；行走速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，其他对象原样传递，实际运动还受底层状态限制。；配置范围：-1～500 |
| [stepSound](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Sound | 读写 | 0 | 脚步音效；对象移动脚步音效ID或名称；数字ID先转换为音效名称，再写入底层移动组件，实际播放由移动状态驱动。 |
| [saySound](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Sound | 读写 | 0 | 待机音效；对象发声音效ID或名称；数字ID先转换为音效名称，再写入底层移动组件，不会因属性赋值立即播放。 |
| [runSpeed](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0 | 疾跑速度；奔跑速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，实际运动还受底层状态限制。；配置范围：-1～500 |
| [flySpeed](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0 | 飞行速度；飞行速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，不会因赋值自动进入飞行状态。；配置范围：-1～500 |
| [flyGlideCooldown](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0.1 | 滑翔触发冷却时间；滑翔随机触发检查的冷却时长，单位秒，面板范围0.1～600；还需概率和持续时间均大于0才启用滑翔。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0.1～600 |
| [flyGlideProbability](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0 | 滑翔触发概率；每次滑翔触发检查的概率，0～1，0表示不触发；还需冷却和持续时间大于0。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～1 |
| [flyGlideDuration](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0.1 | 滑翔持续时间；滑翔持续时长，单位秒；还需冷却和概率大于0。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0.1～600 |
| [swimSpeed](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0 | 游泳速度；游泳速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，实际游泳还受水体和移动状态限制。；配置范围：-1～500 |
| [enableSuspension](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Bool | 读写 | false | 水中悬浮；是否允许水中悬浮，默认false；实际悬浮仍受底层水体与移动状态限制。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [navAdditionalGroup](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 寻路筛选条件 |
| [navAdditionalWaterSurface](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Bool | 读写 | false | 水面；是否将水面纳入寻路筛选条件，默认false；配套垂直偏移见waterSurfaceYoffset。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [waterSurfaceYoffset](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 0 | 水面方块垂直偏移；水面寻路位置相对水面方块的垂直偏移，单位格，面板范围0～0.9；配合水面筛选使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～0.9 |
| [navAdditionalWaterInner](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Bool | 读写 | false | 水下；是否将水下位置纳入寻路筛选条件，默认false。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [navAdditionalWaterOnly](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Bool | 读写 | false | 仅水中；是否将寻路位置限制在水中，默认false；与其他水体筛选条件共同使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [navForceWaterSurface](pages/cmpapis/mob.md#move-properties) | 侧栏；编辑器面板隐藏，使用需验证 | Mini.Bool | 读写 | false | 强制水面运动；是否强制使用水面运动，默认false；字段在面板隐藏，实际运动由底层移动逻辑决定。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [jumpSpeed](pages/cmpapis/mob.md#move-properties) | 侧栏 | Mini.Number | 读写 | 40 | 跳跃力；底层跳跃速度参数，面板范围-1～500；读写原样传给移动组件，不使用行走速度的44倍换算，赋值不会自动起跳。；配置范围：-1～500 |

<a id="cmp-ride"></a>

## Ride — 骑乘组件接口 Ride

来源：[生物对象组件接口](pages/cmpapis/mob.md#component-ride)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetIsPlayerContrl](pages/cmpapis/mob.md#ride-setisplayercontrl) | 侧栏 | 设置允许受控制 | value: Mini.Bool true允许骑乘者控制，false禁止，默认true。 | 未声明。 |
| [GetIsPlayerContrl](pages/cmpapis/mob.md#ride-getisplayercontrl) | 侧栏 | 获取允许受控制 | 无 | result: Mini.Bool 返回底层控制开关；临时坐骑AI执行期间为false；未创建底层RideComponent时为nil。 |
| [SetIsRote](pages/cmpapis/mob.md#ride-setisrote) | 侧栏 | 设置允许自由转动 | value: Mini.Bool 主座位朝向：true独立旋转，false跟随坐骑，默认true。 | 未声明。 |
| [GetIsRote](pages/cmpapis/mob.md#ride-getisrote) | 侧栏 | 获取允许自由转动 | 无 | result: Mini.Bool true允许主座位骑乘者独立旋转，false表示跟随坐骑朝向；无底层RideComponent时返回nil。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [rideMobType](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Ride.RideMobType | 读写 | Ride.RideMobType.Forever | 坐骑类型；坐骑类型：0永久，1临时；此属性的类型引用最初声明的完整枚举。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [enableRide](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Bool | 读写 | true | 骑乘开关；永久坐骑的骑乘开关，默认true；是否能够骑乘还受底层状态及骑乘条件限制。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [foreverSwitch](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Bool | 读写 | false | 驯服后变永久；临时坐骑驯服后是否转为永久坐骑，默认false。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [tempRideSeconds](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Number | 读写 | 1 | 持续时间(秒)；临时坐骑持续时长，单位秒，面板范围1～99999；底层临时骑乘计时到期后处理下坐骑。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：1～99999 |
| [rideByAISwitch](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Bool | 读写 | false | 是否切换AI；是否启用临时坐骑行为树AI，默认false；配套BTreeArray及AI间隔、概率和时长配置使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| [aiIntervalSeconds](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Number | 读写 | 0 | 执行间隔时间(秒)；临时坐骑AI执行间隔，单位秒，面板范围0～99999；仅在临时骑乘与AI相关条件满足时使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～99999 |
| [aiExecProb](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Number | 读写 | 100 | 执行概率；临时坐骑AI每次检查的执行概率，单位百分比，面板范围0～100；底层随机结果与该值比较。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～100 |
| [aiExecSeconds](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Number | 读写 | 999 | 执行持续时间(秒)；临时坐骑AI单次执行时长，单位秒，面板范围1～99999；仅在AI执行分支中使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：1～99999 |
| [ridingConditions](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Ride.RidingConditionType | 读写 | Ride.RidingConditionType.None | 骑乘条件；骑乘条件枚举：0无额外道具条件，1使用道具；写入时更新底层骑乘条件，配套useItem和isUsing使用。 |
| [useItemEnter](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 骑乘条件 |
| [useItem](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Item | 读写 | 29 | 道具；骑乘条件所需道具ID，默认29；字符串先经ModPackMgr分配ID解析，再写入底层，需配合使用道具条件。 |
| [isUsing](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Bool | 读写 | true | 使用后消耗；满足道具骑乘条件时是否消耗所需道具，默认true；false仍检查道具条件，写入时交给底层骑乘组件。 |
| [isCloseAi](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Bool | 读写 | true | 骑乘时关闭生物AI；骑乘时是否关闭坐骑AI，默认true；写入时更新底层坐骑配置，不发起骑乘。 |
| [isPlayerContrl](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Bool | 读写 | true | 骑乘时受控制；是否允许骑乘者控制坐骑，默认true；临时坐骑AI执行期间查询仍为false，写入不发起骑乘。 |
| [speedMultiplier](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Number | 读写 | 1.0 | 速度倍率；骑乘速度倍率，面板范围0.1～10，默认1；写入时交给底层。当前GetSpeedMultiplier未转发底层结果，读取返回nil。；配置范围：0.1～10.0 |
| [isRote](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Bool | 读写 | true | 自由转动；主座位骑乘者是否可独立旋转，默认true；false跟随坐骑朝向，不是坐骑自身转向开关，其他座位使用各自配置。 |
| [ridePosSetEnter](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 骑乘时角色位置 |
| [rideBone](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.SkeletonPoint | 读写 | "200" | 骑乘时角色位置；主座位绑定的骨骼编号字符串，默认200；写入时转换为数值交给底层，读取返回正编号字符串，非正编号为空串。 |
| [position](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(0,0,0) | 位置；主座位相对绑定点的位置{x,y,z}，单位格；写入各分量乘100，读取各分量除100，不改变坐骑世界坐标。；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| [scale](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(1,1,1) | 缩放；主座位骑乘者绑定缩放{x,y,z}，1为原大小；面板各分量范围0.01～999，读写原样交给底层。；配置范围：{x=0.01,y=0.01,z=0.01}～{x=999,y=999,z=999} |
| [rotation](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Vec3 | 读写 | Mini.Vec3(0,0,0) | 旋转；主座位绑定旋转{x,y,z}，单位度；面板各分量范围-360～360，读写原样交给底层。；配置范围：{x=-360,y=-360,z=-360}～{x=360,y=360,z=360} |
| [otherInfo](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) | 乘客位置 |
| [rideHp](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Ride.RidingHpType | 读写 | Ride.RidingHpType.IndependentCalculation | 骑乘时血量相关；骑乘血量关系：0独立计算，1一体血量；写入时更新底层。当前GetRideHp未转发底层结果，读取返回nil。 |
| [itemPermission](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Ride.RidingItemPermissionType | 读写 | Ride.RidingItemPermissionType.None | 骑乘时道具权限；骑乘时道具权限：0无限制，1禁止列表，2允许列表；配套banItems或ableItems使用。当前GetItemPermission未转发底层结果，读取返回nil。 |
| [banItems](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) | 骑乘时禁止道具 |
| [ableItems](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | Mini.Array(Mini.CustomData) | 骑乘时允许道具 |
| [alignRiderBoneId](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.Number | 读写 | 0 | 对齐骑乘者绑点；对齐骑乘者的骨骼绑定点编号，0不启用额外骨骼对齐；底层要求编号大于0且骑乘者身体和实体存在。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～未设上限 |
| [skillScriptNames](pages/cmpapis/mob.md#ride-properties) | 侧栏 | Mini.String | 读写 | "" | SkillScriptNames；坐骑技能脚本名称列表，多个名称以竖线\|分隔，空串无技能；底层加载时拆分并初始化技能，不保证脚本存在或即时重载。 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [Ride.RideMobType](pages/cmpapis/mob.md#ride-enum-ride-ridemobtype) | 侧栏 | Ride.RideMobType.Forever 永久坐骑 |
| [Ride.RidingConditionType](pages/cmpapis/mob.md#ride-enum-ride-ridingconditiontype) | 侧栏 | Ride.RidingConditionType.None 无<br>Ride.RidingConditionType.UseItem 对生物使用道具 |
| [Ride.RidingHpType](pages/cmpapis/mob.md#ride-enum-ride-ridinghptype) | 侧栏 | Ride.RidingHpType.IndependentCalculation 独立计算血量<br>Ride.RidingHpType.OneHp 替角色承受伤害 |
| [Ride.RidingItemPermissionType](pages/cmpapis/mob.md#ride-enum-ride-ridingitempermissiontype) | 侧栏 | Ride.RidingItemPermissionType.None 无限制<br>Ride.RidingItemPermissionType.BanItem 禁止指定道具<br>Ride.RidingItemPermissionType.AbleItem 仅允许指定道具 |

<a id="cmp-backpackcomponent"></a>

## BackpackComponent — 背包组件接口 BackpackComponent

来源：[角色对象组件接口](pages/cmpapis/player.md#component-backpackcomponent)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetAvaterEquipModel](pages/cmpapis/player.md#backpackcomponent-setavaterequipmodel) | 侧栏 | 按道具配置设置外观部位 | index: Mini.Number Avatar部位ID，0（BODY）至10（SKIN）。<br>itemid: Mini.Item 用于提供AvatarPartID的道具配置ID。 | result: Mini.Bool 找到Actor和ToolDef且已调用外观管理器时为true，即使管理器拒绝部位也仍为true；Actor或ToolDef不存在时为false。 |

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [interactMode](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | BackpackComponent.InteractMode | 读写 | BackpackComponent.InteractMode.Interact | 交互模式；背包交互方式配置，当前仅支持交互模式。 |
| [equipItems](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 初始装备 |
| [equipWeapon](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Item | 读写 | 12003 | 武器；生物背包初始化时使用的武器道具配置ID；写入配置不会立即替换当前装备。 |
| [equipHead](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Item | 读写 | 12201 | 头盔；背包初始化时使用的头盔道具配置ID；写入配置不会立即替换当前装备。 |
| [equipBreast](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Item | 读写 | 12202 | 胸甲；背包初始化时使用的胸甲道具配置ID；写入配置不会立即替换当前装备。 |
| [equipLeg](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Item | 读写 | 12203 | 护腿；背包初始化时使用的护腿道具配置ID；写入配置不会立即替换当前装备。 |
| [equipShoe](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Item | 读写 | 12204 | 靴子；背包初始化时使用的鞋子道具配置ID；写入配置不会立即替换当前装备。 |
| [equipCloak](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Item | 读写 | 12205 | 背部（特殊）；背包初始化时使用的披风道具配置ID；写入配置不会立即替换当前装备。 |
| [shortcutItems](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | 未声明 | 初始快捷栏道具 |
| [shortcutItemsGroup](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 初始快捷栏道具 |
| [backpackGridCount](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Number | 读写 | 30 | 背包格子数量；生物背包初始化时申请的背包格子数量；玩家不使用此配置，修改后不会立即调整当前容量。 |
| [backpackItems](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.Array （元素： Mini.CustomData ） | 读写 | 未声明 | 初始背包道具 |
| [backpackItemsGroup](pages/cmpapis/player.md#backpackcomponent-properties) | 侧栏 | Mini.GroupView | 读写 | 未声明 | 初始背包道具 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [BackpackComponent.InteractMode](pages/cmpapis/player.md#backpackcomponent-enum-backpackcomponent-interactmode) | 侧栏 | BackpackComponent.InteractMode.Interact 交互模式 |

<a id="cmp-playercontroller"></a>

## PlayerController — 玩家控制组件接口 PlayerController

来源：[角色对象组件接口](pages/cmpapis/player.md#component-playercontroller)（侧栏）

可见性：侧栏

<a id="cmp-survivecomponent"></a>

## SurviveComponent — 生存组件接口 SurviveComponent

来源：[角色对象组件接口](pages/cmpapis/player.md#component-survivecomponent)（侧栏）

可见性：侧栏

### 公开属性

| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |
|---|---|---|---|---|---|
| [oxygenSwitch](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Bool | 读写 | true | 氧气 |
| [oxygenBaseValue](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 10 | 氧气初始值；配置范围：1～10 |
| [oxygenMaxValue](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 10 | 氧气最大值；配置范围：1～10 |
| [oxygenRecoveryRate](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 1 | 每秒恢复；配置范围：0～10 |
| [oxygenUseRate](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 1 | 氧气每秒消耗；配置范围：0.1～1.9 |
| [addAttrType](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | SurviveComponent.AddAttrType | 读写 | SurviveComponent.AddAttrType.Strenth | 生存属性 |
| [ableSubHP](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Bool | 读写 | true | 过低减少生命 |
| [strenBaseValue](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 100 | 初始体力；配置范围：1～9999 |
| [strenMaxValue](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 100 | 体力上限；配置范围：1～9999 |
| [strenRecoverValue](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 1 | 体力每秒恢复；配置范围：0～999 |
| [strenNatureCost](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 1 | 体力自然消耗量；配置范围：0～999 |
| [strenNatureCostInterval](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 1 | 体力自然消耗间隔；配置范围：0～999 |
| [hungryBaseValue](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 100 | 初始饥饿；配置范围：1～9999 |
| [hungryMaxValue](pages/cmpapis/player.md#survivecomponent-properties) | 侧栏 | Mini.Number | 读写 | 100 | 饥饿上限；配置范围：1～9999 |

### 组件枚举

| 枚举 | 可见性 | 枚举项 |
|---|---|---|
| [SurviveComponent.AddAttrType](pages/cmpapis/player.md#survivecomponent-enum-survivecomponent-addattrtype) | 侧栏 | SurviveComponent.AddAttrType.None 无<br>SurviveComponent.AddAttrType.Hungry 饥饿值<br>SurviveComponent.AddAttrType.Strenth 体力值 |

<a id="introduction-globalfunc-globalfunc"></a>

## globalfunc — 全局函数

来源：[全局函数](pages/introduction/globalfunc.md#json-decode)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [json.decode](pages/introduction/globalfunc.md#json-decode) | 侧栏 | json格式字符串转换table数据 | data: string json字符串 | ret: table 解码后的table |
| [json.encode](pages/introduction/globalfunc.md#json-encode) | 侧栏 | table数据转换json格式字符串 | data: table table数据 | ret: string json格式字符串 |
| [GetWorld](pages/introduction/globalfunc.md#getworld) | 侧栏 | 获取当前世界对象 | 无 | ret: table 世界对象 |
| [print](pages/introduction/globalfunc.md#print) | 侧栏 | 打印信息 | ...:number 或者 string 或者 boolean: 只能传这三种类型数据的不定参数 | 无 |
| [printError](pages/introduction/globalfunc.md#printerror) | 侧栏 | 该方法的主要作用： 打印错误信息 | ...:number 或者 string 或者 boolean: 只能传这三种类型数据的不定参数 | 无 |
| [Class](pages/introduction/globalfunc.md#class) | 侧栏 | 定义类 | classname: string 类名<br>super:string table 父类名 或者 父类原表<br>issingle: boolean 是否单例 | ret: table 对象定义 |
| [Instance](pages/introduction/globalfunc.md#instance) | 侧栏 | 创建类实例 | classname: string 类名 | ret: table 对象实例 |
| [GetInst](pages/introduction/globalfunc.md#getinst) | 侧栏 | 该方法的主要作用： 获取类单例 | classname: string 类名 | ret: table 对象实例 |

<a id="introduction-obj-obj"></a>

## obj — 对象介绍

来源：[对象介绍](pages/introduction/obj.md#getid)（侧栏）

可见性：侧栏

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [GetId](pages/introduction/obj.md#getid) | 侧栏 | 获取游戏对象id | 无 | ret: string 对象id |
| [GetObjType](pages/introduction/obj.md#getobjtype) | 侧栏 | 获取对象类型 | 无 | ret: ObjType 对象类型枚举 |
| [IsValid](pages/introduction/obj.md#isvalid) | 侧栏 | 判断对象是否有效 | 无 | ret: boolean 是否有效 |
| [AddComponent](pages/introduction/obj.md#addcomponent) | 侧栏 | 在对象上添加指定组件 | string 组件id | ret:component 组件对象 |
| [RemoveComponent](pages/introduction/obj.md#removecomponent) | 侧栏 | 删除对象上的指定组件 | string 组件id | ret: 无 |
| [GetComponent](pages/introduction/obj.md#getcomponent) | 侧栏 | 获取对象上的指定组件 | string 组件id | ret: component 组件对象 |
| [Destroy (注意：世界/ui/方块这3种对象类型没有这个接口)](pages/introduction/obj.md#destroy-注意-世界-ui-方块这3种对象类型没有这个接口) | 侧栏 | 该方法的主要作用：销毁对象 | boolean 是否杀死， 只有生物有效， 默认flase | ret: 无 |

<a id="apis-cloudsever-cloudsever"></a>

## CloudSever — 云服模块管理接口 CloudSever

来源：[云服模块管理接口 CloudSever](pages/apis/cloudsever.md#setdatalistbykey)（正文链接（非侧栏））

可见性：正文链接（非侧栏）

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [SetDataListBykey](pages/apis/cloudsever.md#setdatalistbykey) | 正文链接（非侧栏） | 设置表中指定键的值 | libvarid:string:表变量设计名,key:string:获取的键值,value:Any:任意值(number,string,table) | ret: boolean 成功(true) |
| [GetDataListByKey](pages/apis/cloudsever.md#getdatalistbykey) | 正文链接（非侧栏） | 获取表中指定键的值 | libvarid:string:表变量设计名,key:string:获取的键值,callback:function:更新回调(function(code/错误码...)0成功1失败2数据不存在) | ret: boolean 成功(true) |
| [GetRoomID](pages/apis/cloudsever.md#getroomid) | 正文链接（非侧栏） | 获取当前云服房间ID | 无 | ret:boolean:成功(true),roomid:string:房间ID |

<a id="apis-listen-listen"></a>

## Listen — no name管理接口 Listen

来源：[no name管理接口 Listen](pages/apis/listen.md#addgraphicslistenparam)（🔒 隐藏，调用需验证）

可见性：🔒 隐藏，调用需验证

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [AddGraphicsListenParam](pages/apis/listen.md#addgraphicslistenparam) | 🔒 隐藏，调用需验证 | 该方法的主要作用： | — | — |

<a id="apis-planet-planet"></a>

## Planet — Planet管理接口 Planet

来源：[Planet管理接口 Planet](pages/apis/planet.md#releasepreloadedplanet)（🔒 隐藏，调用需验证）

可见性：🔒 隐藏，调用需验证

| 函数 | 可见性 | 说明 | 参数 | 返回值 |
|---|---|---|---|---|
| [ReleasePreloadedPlanet](pages/apis/planet.md#releasepreloadedplanet) | 🔒 隐藏，调用需验证 | 释放预加载星球区块 | mapId: number 星球mapId<br>pos: table 方块坐标{x,z,y=nil} | ret: boolean 是否释放成功 |
| [CreatePlanet](pages/apis/planet.md#createplanet) | 🔒 隐藏，调用需验证 | 创建星球 | prefabId: string / number 星球预制资源ID或星球配置ID<br>pos: table / nil 需要保活的方块坐标{x,z,y=nil}<br>ttlSec: number / nil 保活秒数，nil表示直到ReleasePreloadedPlanet手动释放 | ret: number 1成功，负数失败<br>mapId: number / nil 星球mapId |
| [PreloadPlanet](pages/apis/planet.md#preloadplanet) | 🔒 隐藏，调用需验证 | 预加载星球区块 | prefabId: string / number 星球预制资源ID或星球配置ID<br>pos: table 方块坐标{x,z,y=nil}<br>ttlSec: number / nil 保活秒数，nil表示直到ReleasePreloadedPlanet手动释放 | ret: number 1成功，负数失败<br>mapId: number / nil 星球mapId |
| [TeleportToPlanet](pages/apis/planet.md#teleporttoplanet) | 🔒 隐藏，调用需验证 | 传送到星球 | uin: number / table 玩家uin或uin数组<br>prefabId: string / number 星球预制资源ID或星球配置ID<br>pos: table / nil 目标方块坐标{x,y,z}，nil表示使用目标星球默认 portal/入口点 | ret: number 1成功，负数失败<br>mapId: number / nil 星球mapId。任一玩家传送失败会返回失败，已成功传送的玩家不会回滚 |

