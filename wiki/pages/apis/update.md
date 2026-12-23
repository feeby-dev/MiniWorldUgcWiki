> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/update.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="更新日志"></a>
# 更新日志

<a id="新增接口列表"></a>
## 新增接口列表

<a id="_1-62"></a>
### 1.62+

| 所属对象 | 函数名 | 函数描述 |
|---|---|---|
| CustomUI | [SetMoveState(...)](customui.md#setmovestate) | 元件进入跟随状态 (`1.62+`) |
| Item | [GetCraftDef(...)](item.md#getcraftdef) | 根据ID获取配方 (`1.62+`) |

<a id="_1-60"></a>
### 1.60+

| 所属对象 | 函数名 | 函数描述 |
|---|---|---|
| DisplayBoard | [SetText(...)](displayboard.md#settext) | 设置显示板文本 (`1.60+`) |
| DisplayBoard | [GetText(...)](displayboard.md#gettext) | 获取显示板文本 (`1.60+`) |
| DisplayBoard | [SetImage(...)](displayboard.md#setimage) | 设置显示板图片 (`1.60+`) |

<a id="_1-54"></a>
### 1.54+

| 所属对象 | 函数名 | 函数描述 |
|---|---|---|
| Graphics | [RemoveGraphicsByGraphicsID(...)](graphics.md#removegraphicsbygraphicsid) | 按ID删除图文 (`1.54+`) |
| Player | [GetFriendList(...)](player.md#getfriendlist) | 获取好友列表 (`1.54+`) |
| Player | [SetSettingEnable(...)](player.md#setsettingenable) | 设置游戏开关 (`1.54+`) |
| Player | [SetSettingAbility(...)](player.md#setsettingability) | 设置游戏设置权限 (`1.54+`) |
| Player | [RotateMainModel(...)](player.md#rotatemainmodel) | 旋转玩家模型 (`1.54+`) |
| World | [IsChunkLoaded(...)](world.md#ischunkloaded) | 区块是否加载 (`1.54+`) |
| World | [CanMobSpawnOnPosXZ(...)](world.md#canmobspawnonposxz) | 获取可刷怪的Y坐标 (`1.54+`) |

<a id="_1-52"></a>
### 1.52+

| 所属对象 | 函数名 | 函数描述 |
|---|---|---|
| Item | [GetTags(...)](item.md#gettags) | 获取道具定义中的标签组 (`1.52+`) |
| Map | [IncreasesRankValueAndBlock(...)](map.md#increasesrankvalueandblock) | 阻塞增加排行榜分数 (`1.52+`) |
| Map | [IncreasesRankValueAndCallback(...)](map.md#increasesrankvalueandcallback) | 回调增加排行榜分数 (`1.52+`) |
| Map | [GetRangeIndexsAndCallback(...)](map.md#getrangeindexsandcallback) | 回调获取排行榜名次区间 (`1.52+`) |
| Monster | [GetTags(...)](monster.md#gettags) | 获取生物标签组 (`1.52+`) |

<a id="_1-50"></a>
### 1.50+

| 所属对象 | 函数名 | 函数描述 |
|---|---|---|
| Actor | [IncreasesAttr(...)](actor.md#increasesattr) | 增加角色属性值 (`1.50+`) |
| CustomUI | [DeleteElement(...)](customui.md#deleteelement) | 删除UI元件 (`1.50+`) |
| Data | [IncreasesValue(...)](data.md#increasesvalue) | 数值变量增加值 (`1.50+`) |
| Graphics | [UpdateGraphicsTextById(...)](graphics.md#updategraphicstextbyid) | 更新文字板内容 (`1.50+`) |
| Graphics | [UpdateGraphicsProgressById(...)](graphics.md#updategraphicsprogressbyid) | 更新进度条进度 (`1.50+`) |
| Map | [SetValueAndCallBack(...)](map.md#setvalueandcallback) | 回调设置KV数据 (`1.50+`) |
| Map | [SetValueAndBlock(...)](map.md#setvalueandblock) | 阻塞设置KV数据 (`1.50+`) |
| Map | [RemoveValueAndCallBack(...)](map.md#removevalueandcallback) | 回调删除KV数据 (`1.50+`) |
| Map | [RemoveValueAndBlock(...)](map.md#removevalueandblock) | 阻塞删除KV数据 (`1.50+`) |
| Map | [UpdateValueAndCallback(...)](map.md#updatevalueandcallback) | 回调更新KV数据 (`1.50+`) |
| Map | [GetValueAndCallBack(...)](map.md#getvalueandcallback) | 回调获取KV数据 (`1.50+`) |
| Map | [GetValueAndBlock(...)](map.md#getvalueandblock) | 阻塞获取KV数据 (`1.50+`) |
| Map | [GetIndexValueAndCallback(...)](map.md#getindexvalueandcallback) | 回调获取排行榜指定名次 (`1.50+`) |
| Map | [GetIndexValueAndBlock(...)](map.md#getindexvalueandblock) | 阻塞获取排行榜指定名次 (`1.50+`) |
| Map | [GetNumValuesAndCallback(...)](map.md#getnumvaluesandcallback) | 回调获取排行榜前N条 (`1.50+`) |
| Map | [GetRangeValuesAndCallback(...)](map.md#getrangevaluesandcallback) | 回调获取排行榜分数区间 (`1.50+`) |
| Map | [SetRankValueAndBlock(...)](map.md#setrankvalueandblock) | 阻塞设置排行榜分数 (`1.50+`) |
| Map | [ClearData(...)](map.md#cleardata) | 清空表数据 (`1.50+`) |
| Player | [RemovePlayer(...)](player.md#removeplayer) | 将玩家移出本局 (`1.50+`) |
| World | [AddGravity(...)](world.md#addgravity) | 增加重力 (`1.50+`) |

<a id="_1-48"></a>
### 1.48+

| 所属对象 | 函数名 | 函数描述 |
|---|---|---|
| Backpack | [SetGridsLock(...)](backpack.md#setgridslock) | 设置背包格锁定状态 (`1.48+`) |
| Backpack | [SetBackPackNum(...)](backpack.md#setbackpacknum) | 设置背包数量 (`1.48+`) |
| Backpack | [CreateItemInstInBackpack(...)](backpack.md#createiteminstinbackpack) | 创建道具实例到背包 (`1.48+`) |
| Backpack | [IsLock(...)](backpack.md#islock) | 获取背包格是否锁定 (`1.48+`) |
| Backpack | [GetGridAttr(...)](backpack.md#getgridattr) | 获取背包格属性 (`1.48+`) |
| Backpack | [SetGridAttr(...)](backpack.md#setgridattr) | 设置背包格属性 (`1.48+`) |
| Block | [SetBlockData(...)](block.md#setblockdata) | 设置方块数据 (`1.48+`) |
| Block | [SetBlockTextureColor(...)](block.md#setblocktexturecolor) | 设置方块纹理颜色 (`1.48+`) |
| Item | [GetItemInstFacade(...)](item.md#getiteminstfacade) | 获取具有道具实例ID的道具外观 (`1.48+`) |
| Item | [GetGridAttr(...)](item.md#getgridattr) | 获取掉落物或者投掷物的格子属性 (`1.48+`) |
| WorldContainer | [SwapContainerItem(...)](worldcontainer.md#swapcontaineritem) | 交换容器与背包道具 (`1.48+`) |
| WorldContainer | [GetGridAttr(...)](worldcontainer.md#getgridattr) | 获取格子属性 (`1.48+`) |

<a id="_1-47"></a>
### 1.47+

| 所属对象 | 函数名 | 函数描述 |
|---|---|---|
| Backpack | [DiscardItem(...)](backpack.md#discarditem) | 丢弃背包格道具 (`1.47+`) |
| Backpack | [GetGridInfos(...)](backpack.md#getgridinfos) | 批量获取背包格信息 (`1.47+`) |
| Backpack | [LoadGridInfos(...)](backpack.md#loadgridinfos) | 加载背包和快捷栏格子信息数据 (`1.47+`) |
| Backpack | [DecodeGridInfo(...)](backpack.md#decodegridinfo) | 解析格子信息 (`1.47+`) |
| Backpack | [EncodeTableGridInfo(...)](backpack.md#encodetablegridinfo) | 打包格子信息 (`1.47+`) |
| Backpack | [ClearGrids(...)](backpack.md#cleargrids) | 批量清理背包格 (`1.47+`) |
| Backpack | [GetAllBackPackInstanceIds(...)](backpack.md#getallbackpackinstanceids) | 获取背包所有道具实例ID (`1.47+`) |
| Backpack | [CreateGunInBackpack(...)](backpack.md#createguninbackpack) | 创建枪械到背包 (`1.47+`) |
| Backpack | [GetInstIdByGridIndex(...)](backpack.md#getinstidbygridindex) | 根据背包索引获取道具实例ID (`1.47+`) |
| Backpack | [GetGunInstIdInBackpack(...)](backpack.md#getguninstidinbackpack) | 获取背包所有枪械实例ID (`1.47+`) |
| Block | [IsSolidBlock(...)](block.md#issolidblock) | 判断是否为固体方块 (`1.47+`) |
| Block | [IsLiquidBlock(...)](block.md#isliquidblock) | 判断是否为液体方块 (`1.47+`) |
| Block | [IsAirBlock(...)](block.md#isairblock) | 判断是否为空气方块 (`1.47+`) |
| Block | [GetBlockPowerStatus(...)](block.md#getblockpowerstatus) | 获取方块通电状态 (`1.47+`) |
| Block | [PlayCrackEffect(...)](block.md#playcrackeffect) | 播放方块裂纹特效 (`1.47+`) |
| Block | [PlayDestroyEffect(...)](block.md#playdestroyeffect) | 播放方块损毁特效 (`1.47+`) |
| Block | [GetBlockDropItemType(...)](block.md#getblockdropitemtype) | 获取方块掉落物信息 (`1.47+`) |
| Block | [GetBlockDropExp(...)](block.md#getblockdropexp) | 获取方块采集经验 (`1.47+`) |
| Buff | [GetBuffList(...)](buff.md#getbufflist) | 获取效果列表 (`1.47+`) |
| Buff | [GetBuffNumByBuffid(...)](buff.md#getbuffnumbybuffid) | 获取效果数量 (`1.47+`) |
| CloudSever | [GetRoomID(...)](cloudsever.md#getroomid) | 获取当前云服房间ID (`1.47+`) |
| GameObject | [GetObjectPrefab(...)](gameobject.md#getobjectprefab) | 获取对象预制ID (`1.47+`) |
| Graphics | [ReplaceAllGraphics(...)](graphics.md#replaceallgraphics) | 迁移所有图文到目标对象 (`1.47+`) |
| Item | [GetCraftIDNum(...)](item.md#getcraftidnum) | 获取道具配方数量 (`1.47+`) |
| Item | [GetCraftMaterialAndNum(...)](item.md#getcraftmaterialandnum) | 获取道具配方材料与数量 (`1.47+`) |
| Item | [CreateItemInstInWorld(...)](item.md#createiteminstinworld) | 在位置上创建道具掉落物 (`1.47+`) |
| Item | [ModifyGunAttribute(...)](item.md#modifygunattribute) | 修改枪械道具实例的属性 (`1.47+`) |
| Item | [GetGunAttribute(...)](item.md#getgunattribute) | 获取枪械道具实例的属性 (`1.47+`) |
| Item | [GetGunPrefabAttribute(...)](item.md#getgunprefabattribute) | 获取枪预制的属性 (`1.47+`) |
| Item | [GetItemIdByInstanceId(...)](item.md#getitemidbyinstanceid) | 根据道具实例ID获取道具ID (`1.47+`) |
| Item | [AddSubModelPart(...)](item.md#addsubmodelpart) | 给道具实例添加一个模型子部件 (`1.47+`) |
| Item | [DeleteSubModelPart(...)](item.md#deletesubmodelpart) | 删除一个道具实例的模型子部件 (`1.47+`) |
| Item | [ReplaceSubModelPart(...)](item.md#replacesubmodelpart) | 修改一个道具实例的模型子部件 (`1.47+`) |
| Item | [SetStringCustomData(...)](item.md#setstringcustomdata) | 设置道具实例的自定义数据string (`1.47+`) |
| Item | [SetBoolCustomData(...)](item.md#setboolcustomdata) | 设置道具实例的自定义数据bool (`1.47+`) |
| Item | [SetNumberCustomData(...)](item.md#setnumbercustomdata) | 设置道具实例的自定义数据number (`1.47+`) |
| Item | [SetObjCustomData(...)](item.md#setobjcustomdata) | 设置道具实例的自定义数据Object (`1.47+`) |
| Item | [SetArrayCustomData(...)](item.md#setarraycustomdata) | 设置道具实例的自定义数据Array (`1.47+`) |
| Item | [GetStringCustomData(...)](item.md#getstringcustomdata) | 获取道具实例的自定义数据string (`1.47+`) |
| Item | [GetBoolCustomData(...)](item.md#getboolcustomdata) | 获取道具实例的自定义数据bool (`1.47+`) |
| Item | [GetNumberCustomData(...)](item.md#getnumbercustomdata) | 获取道具实例的自定义数据number (`1.47+`) |
| Item | [GetObjCustomData(...)](item.md#getobjcustomdata) | 获取道具实例的自定义数据Object (`1.47+`) |
| Item | [GetArrayCustomData(...)](item.md#getarraycustomdata) | 获取道具实例的自定义数据Array (`1.47+`) |
| Monster | [GetActorName(...)](monster.md#getactorname) | 获取生物类型名称 (`1.47+`) |
| Monster | [GetMonsterDefLevelExp(...)](monster.md#getmonsterdeflevelexp) | 获取击杀掉落经验 (`1.47+`) |
| Monster | [SetMonsterDefLevelExp(...)](monster.md#setmonsterdeflevelexp) | 设置击杀掉落经验 (`1.47+`) |
| Monster | [CanSee(...)](monster.md#cansee) | 怪物是否可见目标 (`1.47+`) |
| Monster | [GetDropItemInfo(...)](monster.md#getdropiteminfo) | 获取生物的掉落物信息 (`1.47+`) |
| Player | [RotateCameraToActor(...)](player.md#rotatecameratoactor) | 旋转摄像机朝向目标 (`1.47+`) |
| Player | [GetRayOriginPos(...)](player.md#getrayoriginpos) | 获取射线起点位置 (`1.47+`) |
| Player | [OpenDevGoodsBuyDialog(...)](player.md#opendevgoodsbuydialog) | 打开开发者商品购买弹框 (`1.47+`) |
| Player | [OpenDevGoodsBuyDetailedDialog(...)](player.md#opendevgoodsbuydetaileddialog) | 打开开发者商品详情页 (`1.47+`) |
| Player | [OpenDevStore(...)](player.md#opendevstore) | 打开开发者商店 (`1.47+`) |
| Player | [OpenDevStoreTab(...)](player.md#opendevstoretab) | 打开开发者商店二级分类 (`1.47+`) |
| Player | [OpenDevGoodsPage(...)](player.md#opendevgoodspage) | 打开开发者商店一级页面 (`1.47+`) |
| Player | [ClearMotion(...)](player.md#clearmotion) | 清空运动趋势 (`1.47+`) |
| Player | [GetScreenSpacePos(...)](player.md#getscreenspacepos) | 获取屏幕坐标 (`1.47+`) |
| Player | [GetScreenSpacePosV2(...)](player.md#getscreenspaceposv2) | 获取屏幕坐标V2 (`1.47+`) |
| Player | [ChangPlayerMoveType(...)](player.md#changplayermovetype) | 切换移动方式 (`1.47+`) |
| Player | [PlayAdvertising(...)](player.md#playadvertising) | 播放广告 (`1.47+`) |
| Player | [GetViewMode(...)](player.md#getviewmode) | 获取视角模式 (`1.47+`) |
| Player | [GetRevivePoint(...)](player.md#getrevivepoint) | 获取复活点 (`1.47+`) |
| World | [FindCanSpawnMobPosList(...)](world.md#findcanspawnmobposlist) | 查找附近可刷怪位置列表 (`1.47+`) |
| World | [FindNearestPlayerByPos(...)](world.md#findnearestplayerbypos) | 获取离指定位置最近的玩家 (`1.47+`) |
| World | [IsDaytime(...)](world.md#isdaytime) | 是否白天 (`1.47+`) |
| World | [GetBiomeType(...)](world.md#getbiometype) | 获取地形类型 (`1.47+`) |
| World | [FindEcosystem(...)](world.md#findecosystem) | 查找地形位置 (`1.47+`) |
| World | [SetWorldCreateMobRule(...)](world.md#setworldcreatemobrule) | 设置世界生物生成规则 (`1.47+`) |
| World | [SetPlantGrowRate(...)](world.md#setplantgrowrate) | 设置农作物生长倍率 (`1.47+`) |
| World | [SetInnerViewEnable(...)](world.md#setinnerviewenable) | 设置内置界面启用 (`1.47+`) |
| World | [SetMidJoin(...)](world.md#setmidjoin) | 设置中途加入开关 (`1.47+`) |
| World | [GetGameMode(...)](world.md#getgamemode) | 获取游戏模式 (`1.47+`) |

<a id="新增事件列表"></a>
## 新增事件列表
