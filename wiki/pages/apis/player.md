> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/player.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="玩家模块管理接口-player"></a>
# 玩家模块管理接口 `Player`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [GetHostUin(...)](#gethostuin) | 获取房主Uin |
| 2 | [SetGameResults(...)](#setgameresults) | 设置对局结果 |
| 3 | [SetGameWin(...)](#setgamewin) | 设置玩家胜利 |
| 4 | [GetCurToolID(...)](#getcurtoolid) | 获取手持道具ID |
| 5 | [GetShotcutIndex(...)](#getshotcutindex) | 获取当前快捷栏索引（索引从1开始） |
| 6 | [SetShotcutIndex(...)](#setshotcutindex) | 设置当前快捷栏索引 |
| 7 | [SetSkillCD(...)](#setskillcd) | 设置技能CD |
| 8 | [ReviveToPos(...)](#revivetopos) | 玩家在指定位置复活 |
| 9 | [SetRevivePoint(...)](#setrevivepoint) | 设置玩家复活点 |
| 10 | [NotifyGameInfo2Self(...)](#notifygameinfo2self) | 显示飘窗文字 |
| 11 | [KickPlayer(...)](#kickplayer) | 移除玩家 |
| 12 | [RotateCamera(...)](#rotatecamera) | 旋转摄像机角度 |
| 13 | [ShakeCamera(...)](#shakecamera) | 抖动镜头 |
| 14 | [StopShakeCamera(...)](#stopshakecamera) | 停止抖动镜头 |
| 15 | [RotateCameraToActor(...)](#rotatecameratoactor) | 旋转摄像机朝向目标 |
| 16 | [ChangeViewMode(...)](#changeviewmode) | 切换视角模式 |
| 17 | [IsEquipByResID(...)](#isequipbyresid) | 是否装备指定装备 |
| 18 | [IsHandWeaponSpellEnhancementActive(...)](#ishandweaponspellenhancementactive) | 手持武器铭刻法术强化方向激活状态 |
| 19 | [GetAimPos(...)](#getaimpos) | 获取准心位置 |
| 20 | [GetAimDir(...)](#getaimdir) | 获取准心方向 |
| 21 | [GetRayOriginPos(...)](#getrayoriginpos) | 获取射线起点位置 |
| 22 | [PlayMusic(...)](#playmusic) | 播放背景音乐2D |
| 23 | [StopMusic(...)](#stopmusic) | 停止背景音乐2D |
| 24 | [PauseMusic(...)](#pausemusic) | 暂停/恢复背景音乐 |
| 25 | [OpenUIView(...)](#openuiview) | 打开UI界面 |
| 26 | [HideUIView(...)](#hideuiview) | 隐藏UI界面 |
| 27 | [GetClientInfo(...)](#getclientinfo) | 获取客机类型 |
| 28 | [GetNickname(...)](#getnickname) | 获取玩家昵称 |
| 29 | [OpenDevGoodsBuyDialog(...)](#opendevgoodsbuydialog) | 打开开发者商品购买弹框 |
| 30 | [OpenDevGoodsBuyDetailedDialog(...)](#opendevgoodsbuydetaileddialog) | 打开开发者商品详情页 |
| 31 | [OpenDevStore(...)](#opendevstore) | 打开开发者商店 |
| 32 | [OpenDevStoreTab(...)](#opendevstoretab) | 打开开发者商店二级分类 |
| 33 | [OpenDevGoodsPage(...)](#opendevgoodspage) | 打开开发者商店一级页面 |
| 34 | [GetMiniCurrency(...)](#getminicurrency) | 获取迷你币数量 |
| 35 | [GetPlayerCostStatic(...)](#getplayercoststatic) | 获取玩家消费统计 |
| 36 | [StandReportEvent(...)](#standreportevent) | 上报埋点事件 |
| 37 | [ClearMotion(...)](#clearmotion) | 清空运动趋势 |
| 38 | [SetMobileVibrate(...)](#setmobilevibrate) | 手机震动 |
| 39 | [GetScreenSpacePos(...)](#getscreenspacepos) | 获取屏幕坐标 |
| 40 | [GetScreenSpacePosV2(...)](#getscreenspaceposv2) | 获取屏幕坐标V2 |
| 41 | [SendFriendApply(...)](#sendfriendapply) | 发送好友申请 |
| 42 | [SetCameraPosTransformTo(...)](#setcamerapostransformto) | 摄像机移动到位置 |
| 43 | [SetCameraRotTransformTo(...)](#setcamerarottransformto) | 摄像机旋转到角度 |
| 44 | [SetCameraFovTransformTo(...)](#setcamerafovtransformto) | 摄像机FOV到值 |
| 45 | [SetCameraPosTransformBy(...)](#setcamerapostransformby) | 摄像机按偏移移动 |
| 46 | [SetCameraRotTransformBy(...)](#setcamerarottransformby) | 摄像机相对旋转 |
| 47 | [SetCameraFovTransformBy(...)](#setcamerafovtransformby) | 摄像机按偏移调整视野 |
| 48 | [SetCameraAttrState(...)](#setcameraattrstate) | 设置摄像机属性开关 |
| 49 | [SetCameraRotMode(...)](#setcamerarotmode) | 设置摄像机旋转模式 |
| 50 | [SetCameraMountObj(...)](#setcameramountobj) | 摄像机挂载对象 |
| 51 | [SetCameraMountPos(...)](#setcameramountpos) | 摄像机挂载位置 |
| 52 | [ResetCameraAttr(...)](#resetcameraattr) | 重置摄像机 |
| 53 | [OpenBoxByPos(...)](#openboxbypos) | 打开箱子 |
| 54 | [GetFirstInviter(...)](#getfirstinviter) | 获取首次邀请人 |
| 55 | [HasFriend(...)](#hasfriend) | 是否好友 |
| 56 | [GetMiniVipLevel(...)](#getminiviplevel) | 获取VIP等级 |
| 57 | [ChangPlayerMoveType(...)](#changplayermovetype) | 切换移动方式 |
| 58 | [GunGetMagazine(...)](#gungetmagazine) | 获取弹匣子弹数 |
| 59 | [PlayAdvertising(...)](#playadvertising) | 播放广告 |
| 60 | [OpenInnerView(...)](#openinnerview) | 打开/关闭游戏内弹窗 |
| 61 | [SetItemAttAction(...)](#setitemattaction) | 设置道具能力开关 |
| 62 | [ForceOpenBoxUI(...)](#forceopenboxui) | 强制打开箱子UI |
| 63 | [ItemSkillCDEnter(...)](#itemskillcdenter) | 道具技能进入冷却 |
| 64 | [ItemSkillCDDone(...)](#itemskillcddone) | 道具技能结束冷却 |
| 65 | [SetGunActionState(...)](#setgunactionstate) | 设置枪械动作开关 |
| 66 | [GetViewMode(...)](#getviewmode) | 获取视角模式 |
| 67 | [GetRevivePoint(...)](#getrevivepoint) | 获取复活点 |
| 68 | [GetRentCloudServerOwner(...)](#getrentcloudserverowner) | 获取云房间房主 |
| 69 | [RemovePlayer(...)](#removeplayer) | 将玩家移出本局 |
| 70 | [GetFriendList(...)](#getfriendlist) | 获取好友列表 |
| 71 | [SetSettingEnable(...)](#setsettingenable) | 设置游戏开关 |
| 72 | [SetSettingAbility(...)](#setsettingability) | 设置游戏设置权限 |
| 73 | [RotateMainModel(...)](#rotatemainmodel) | 旋转玩家模型 |
| 74 | [EnterGunState(...)](#entergunstate) | 进入枪械状态 |
| 75 | [LevelGunState(...)](#levelgunstate) | 离开枪械状态 |

<a id="gethostuin"></a>
## GetHostUin

- 参数及类型： 无
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) / nil 玩家Uin
- 该方法的其他说明： 获取房主Uin（云服/房间服环境优先走房主Uin）
- 具体使用案例如下：

```lua
    local uin = Player:GetHostUin()
```

<a id="setgameresults"></a>
## SetGameResults

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - result:[**`number`**](global.md#lua_type) 游戏结果（TeamResults）[**TeamResults**](global.md#游戏战斗结果)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置玩家的对局结果
- 具体使用案例如下：

```lua
    local result = Player:SetGameResults(playerId, TeamResults.Win)
```

<a id="setgamewin"></a>
## SetGameWin

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 结束游戏并将指定玩家设为胜者（会触发游戏结算）
- 具体使用案例如下：

```lua
    local result = Player:SetGameWin(playerId)
```

<a id="getcurtoolid"></a>
## GetCurToolID

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) / nil 道具ID
- 该方法的其他说明： 获取玩家当前手持道具ID
- 具体使用案例如下：

```lua
    local toolID = Player:GetCurToolID(playerId)
```

<a id="getshotcutindex"></a>
## GetShotcutIndex

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) / nil 索引值
- 该方法的其他说明： 获取玩家当前选中快捷栏索引（索引从1开始）
- 具体使用案例如下：

```lua
    local index = Player:GetShotcutIndex(playerId)
```

<a id="setshotcutindex"></a>
## SetShotcutIndex

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - index:[**`number`**](global.md#lua_type) 快捷栏索引（1~8）
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置玩家当前选中快捷栏索引（1~8）
- 具体使用案例如下：

```lua
    local result = Player:SetShotcutIndex(playerId, 2)
```

<a id="setskillcd"></a>
## SetSkillCD

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型或资源id
  - cd:[**`number`**](global.md#lua_type) 冷却时间
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置道具技能冷却时间
- 具体使用案例如下：

```lua
    local result1 = Player:SetSkillCD(playerId, 12005, 10)
```

<a id="revivetopos"></a>
## ReviveToPos

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - x:[**`number`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 方块坐标x或坐标表{x=方块坐标x,y=方块坐标y,z=方块坐标z,worldId=星球ID}
  - y:[**`number`**](global.md#lua_type) / nil 方块坐标y
  - z:[**`number`**](global.md#lua_type) / nil 方块坐标z
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 使玩家在指定方块坐标位置复活（支持传入坐标表）
- 具体使用案例如下：

```lua
    local result = Player:ReviveToPos(playerId, x, y, z)
```

<a id="setrevivepoint"></a>
## SetRevivePoint

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - x:[**`number`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 方块坐标x或坐标表{x=方块坐标x,y=方块坐标y,z=方块坐标z,worldId=星球ID}
  - y:[**`number`**](global.md#lua_type) / nil 方块坐标y
  - z:[**`number`**](global.md#lua_type) / nil 方块坐标z
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置玩家复活点（方块坐标）
- 具体使用案例如下：

```lua
    local result = Player:SetRevivePoint(playerId, x, y, z)
```

<a id="notifygameinfo2self"></a>
## NotifyGameInfo2Self

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - info:[**`string`**](global.md#lua_type) 文本内容
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 对玩家显示飘窗文字
- 具体使用案例如下：

```lua
    local result = Player:NotifyGameInfo2Self(playerId, "飘窗提示")
```

<a id="kickplayer"></a>
## KickPlayer

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的主要作用： 移除玩家
- 具体使用案例如下：

```lua
    --会真实剔除玩家,断开连接

    local result = Player:KickPlayer(playerId)
```

<a id="rotatecamera"></a>
## RotateCamera

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - yaw:[**`number`**](global.md#lua_type) 视角偏航角
  - pitch:[**`number`**](global.md#lua_type) 视角俯仰角
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 旋转玩家摄像机角度（支持平滑/修正Yaw）
- 具体使用案例如下：

```lua
    local result = Player:RotateCamera(playerId, 45, 45)
```

<a id="shakecamera"></a>
## ShakeCamera

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - duration:[**`number`**](global.md#lua_type) 持续时间
  - power:[**`number`**](global.md#lua_type) 强度（1~1000）
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 抖动玩家镜头
- 具体使用案例如下：

```lua
    local result1 = Player:ShakeCamera(playerId, 1, 20)
```

<a id="stopshakecamera"></a>
## StopShakeCamera

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 停止抖动玩家镜头
- 具体使用案例如下：

```lua
    local result2 = Player:StopShakeCamera(playerId)
```

<a id="rotatecameratoactor"></a>
## RotateCameraToActor

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - targetid:[**`number`**](global.md#lua_type) 目标对象objid
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 将玩家摄像机朝向指定目标对象
- 具体使用案例如下：

```lua
    local result = Player:RotateCameraToActor(playerId, objId)
```

<a id="changeviewmode"></a>
## ChangeViewMode

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - viewmode:[**`number`**](global.md#lua_type) 视角枚举(ViewPortType)[**ViewPortType**](global.md#视口方向)
  - islock:bool是否锁定
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 切换玩家视角模式
- 具体使用案例如下：

```lua
    local view = ViewPortType.Back -- 背视角

    local result = Player:ChangeViewMode(playerId, view, false)
```

<a id="isequipbyresid"></a>
## IsEquipByResID

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型或资源id
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否已装备
- 该方法的其他说明： 判断玩家是否装备了指定装备（支持资源id或道具类型）
- 具体使用案例如下：

```lua
    local result = Player:IsEquipByResID(playerId, 12202)
```

<a id="ishandweaponspellenhancementactive"></a>
## IsHandWeaponSpellEnhancementActive

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
  - enhanceIndex:[**`number`**](global.md#lua_type) 强化方向索引(1-8)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否激活
- 该方法的其他说明： 判断玩家当前手持武器的铭刻法术强化方向是否激活
- 具体使用案例如下：

```lua
    local Spellix = 1 -- 强化方向索引

    local spellEnhanced = Player:IsHandWeaponSpellEnhancementActive(playerId, Spellix)
```

<a id="getaimpos"></a>
## GetAimPos

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - x:[**`number`**](global.md#lua_type) / nil 坐标x
  - y:[**`number`**](global.md#lua_type) / nil 坐标y
  - z:[**`number`**](global.md#lua_type) / nil 坐标z
- 该方法的其他说明： 获取玩家准心射线命中点位置
- 具体使用案例如下：

```lua
    local aimX, aimY, aimZ = Player:GetAimPos(playerId)
```

<a id="getaimdir"></a>
## GetAimDir

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - dir:[**`table`**](global.md#lua_type) / nil 单位方向向量{x=单位方向x,y=单位方向y,z=单位方向z}
- 该方法的其他说明： 获取玩家准心方向单位向量
- 具体使用案例如下：

```lua
    local result = Player:GetAimDir(playerId)
```

<a id="getrayoriginpos"></a>
## GetRayOriginPos

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - x:[**`number`**](global.md#lua_type) / nil 坐标x
  - y:[**`number`**](global.md#lua_type) / nil 坐标y
  - z:[**`number`**](global.md#lua_type) / nil 坐标z
- 该方法的其他说明： 获取玩家射线检测起点位置
- 具体使用案例如下：

```lua
    local result = Player:GetRayOriginPos(playerId)
```

<a id="playmusic"></a>
## PlayMusic

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - musicId:[**`string`**](global.md#lua_type) 声音ID
  - volume:[**`number`**](global.md#lua_type) 音量
  - pitch:[**`number`**](global.md#lua_type) 音调
  - isLoop:bool是否循环
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 对玩家播放2D背景音乐
- 具体使用案例如下：

```lua
    local result = Player:PlayMusic(playerId, 10002, 100, 1, true)
```

<a id="stopmusic"></a>
## StopMusic

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - musicId:[**`string`**](global.md#lua_type) 声音ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 停止玩家播放的2D背景音乐
- 具体使用案例如下：

```lua
    local result3 = Player:StopMusic(playerId, 10002)
```

<a id="pausemusic"></a>
## PauseMusic

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - musicId:[**`string`**](global.md#lua_type) 声音ID
  - pause:booltrue暂停/false恢复
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 暂停或恢复玩家播放的背景音乐
- 具体使用案例如下：

```lua
    local result2 = Player:PauseMusic(playerId, 10002, true)
```

<a id="openuiview"></a>
## OpenUIView

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - uiname:[**`number`**](global.md#lua_type) 自定义UIID
  - effectid:[**`number`**](global.md#lua_type) / nil 动作ID(可缺省)
  - time:[**`number`**](global.md#lua_type) / nil 动画时间(可缺省)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 打开一个自定义UI界面（可选播放动作与动画时间）
- 具体使用案例如下：

```lua
    local openResult = Player:OpenUIView(playerId, "7482986899365911542-22886")
```

<a id="hideuiview"></a>
## HideUIView

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - uiname:[**`number`**](global.md#lua_type) 自定义UIID
  - effectid:[**`number`**](global.md#lua_type) / nil 动作ID(可缺省)
  - time:[**`number`**](global.md#lua_type) / nil 动画时间(可缺省)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 隐藏一个自定义UI界面（可选播放动作与动画时间）
- 具体使用案例如下：

```lua
    local hideResult = Player:HideUIView(playerId, "7482986899365911542-22886")
```

<a id="getclientinfo"></a>
## GetClientInfo

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) / nil 玩家Uin（兼容参数，当前未使用）
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) 设备类型（DeviceType：1 PC 2 Android 3 iOS）
- 该方法的其他说明： 获取当前客户端设备类型
- 具体使用案例如下：

```lua
    local result = Player:GetClientInfo(playerId)
```

<a id="getnickname"></a>
## GetNickname

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - name:[**`string`**](global.md#lua_type) / nil 玩家昵称
- 该方法的其他说明： 获取玩家昵称
- 具体使用案例如下：

```lua
    local result = Player:GetNickname(playerId)
```

<a id="opendevgoodsbuydialog"></a>
## OpenDevGoodsBuyDialog

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - devGoodsId:[**`number`**](global.md#lua_type) 商品ID
  - customDesc:[**`string`**](global.md#lua_type) 自定义商品描述
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 打开开发者商店商品购买弹框（开发者账号和自定义按钮点击事件可用）
- 具体使用案例如下：

```lua
    local itemid = "r2_7485931052202679286_22924" --自定义道具

    local result = Player:OpenDevGoodsBuyDialog(playerId, itemid, "自动测试商品")
```

<a id="opendevgoodsbuydetaileddialog"></a>
## OpenDevGoodsBuyDetailedDialog

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - devGoodsId:[**`number`**](global.md#lua_type) 商品ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 打开开发者商店商品详情页（仅开发者可用）
- 具体使用案例如下：

```lua
    local itemid = "r2_7485931052202679286_22924" --自定义道具

    local result = Player:OpenDevGoodsBuyDetailedDialog(playerId, itemid)
```

<a id="opendevstore"></a>
## OpenDevStore

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 打开开发者商店（仅开发者可用）
- 具体使用案例如下：

```lua
    local result = Player:OpenDevStore(playerId)
```

<a id="opendevstoretab"></a>
## OpenDevStoreTab

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - page:[**`string`**](global.md#lua_type) 分类页码
  - name:[**`string`**](global.md#lua_type) 分类名称
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 打开开发者商品二级分类页（仅开发者可用）
- 具体使用案例如下：

```lua
    local page =  "1#1|1" --二级分类全部

    local result = Player:OpenDevStoreTab(playerId, page, "test")
```

<a id="opendevgoodspage"></a>
## OpenDevGoodsPage

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - pagetype:[**`number`**](global.md#lua_type) 页面枚举值(MiniShopPage)[**MiniShopPage**](global.md#开发者商店页面类型)
  - pagetitle:[**`string`**](global.md#lua_type) 页面标题
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 打开开发者商店页一级页面（仅开发者可用）
- 具体使用案例如下：

```lua
    local page = MiniShopPage.Skin

    local result = Player:OpenDevGoodsPage(playerId, page, "自动测试")
```

<a id="getminicurrency"></a>
## GetMiniCurrency

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - itype:[**`number`**](global.md#lua_type) 币种类型(MiniCurrency)[**MiniCurrency**](global.md#货币类型)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 数量
- 该方法的其他说明： 获取本地玩家迷你币数量(阻塞等待函数)
- 具体使用案例如下：

```lua
    local result = Player:GetMiniCurrency(playerId, MiniCurrency.MiniCoin)
```

<a id="getplayercoststatic"></a>
## GetPlayerCostStatic

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - tbegin:[**`number`**](global.md#lua_type) 开始时间
  - tend:[**`number`**](global.md#lua_type) 结束时间
  - costtype:[**`number`**](global.md#lua_type) 查询类型（MiniCurrency）[**MiniCurrency**](global.md#货币类型)
- 返回值及类型：
  - icount:[**`number`**](global.md#lua_type) 消费数量（-1表示失败）
- 该方法的其他说明： 获取玩家消费统计（有5s冷却限制，频繁调用可能失败）
- 具体使用案例如下：

```lua
    local endtime = os.time()

    local starttime = os.time() - 24 * 60 * 60

    local result = Player:GetPlayerCostStatic(playerId, starttime, endtime, MiniCurrency.MiniCoin)
```

<a id="standreportevent"></a>
## StandReportEvent

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - eventstr:[**`string`**](global.md#lua_type) 事件名称
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 上报玩家自定义埋点事件
- 具体使用案例如下：

```lua
    playerId = Player:GetHostUin()

    local result = Player:StandReportEvent(playerId, "自动测试上报")
```

<a id="clearmotion"></a>
## ClearMotion

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 清空玩家运动趋势（配合“禁止移动”使用）
- 具体使用案例如下：

```lua
    local result = Player:ClearMotion(playerId)
```

<a id="setmobilevibrate"></a>
## SetMobileVibrate

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - time:[**`number`**](global.md#lua_type) 震动时长(ms)
  - amplitude:[**`number`**](global.md#lua_type) 震动强度(1~255)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 触发玩家手机震动
- 具体使用案例如下：

```lua
    local result = Player:SetMobileVibrate(playerId, 1, 20)
```

<a id="getscreenspacepos"></a>
## GetScreenSpacePos

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - x:[**`number`**](global.md#lua_type) 坐标x(cm)
  - y:[**`number`**](global.md#lua_type) 坐标y(cm)
  - z:[**`number`**](global.md#lua_type) 坐标z(cm)
- 返回值及类型： retX:number:x坐标 retY:number:y坐标
- 该方法的其他说明： 根据玩家Uin与3D坐标计算屏幕2D坐标（需要注意这里的X、Y、Z需要将方块坐标*100后来使用，例如原方块坐标为（1 ，7 ，1），则需要传入（100，700，100），之后版本会新增接口替代该接口。）
- 具体使用案例如下：

```lua
    local x, y, z = Player:GetAimPos(playerId)

    -- 旧接口使用厘米坐标；GetAimPos 返回方块坐标。

    local worldX, worldY, worldZ = x and x * 100, y and y * 100, z and z * 100

    local screenX, screenY = Player:GetScreenSpacePos(playerId, worldX, worldY, worldZ)
```

<a id="getscreenspaceposv2"></a>
## GetScreenSpacePosV2

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - x:[**`number`**](global.md#lua_type) 方块坐标x
  - y:[**`number`**](global.md#lua_type) 方块坐标y
  - z:[**`number`**](global.md#lua_type) 方块坐标z
- 返回值及类型： retX:number:x坐标 retY:number:y坐标
- 该方法的其他说明： 根据玩家Uin与方块坐标计算屏幕2D坐标（不能高频调用）
- 具体使用案例如下：

```lua
    local x, y, z = Player:GetAimPos(playerId)

    local screenX, screenY = Player:GetScreenSpacePosV2(playerId, x, y, z)
```

<a id="sendfriendapply"></a>
## SendFriendApply

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - uin2:[**`number`**](global.md#lua_type) 目标玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 向指定玩家发送好友申请
- 具体使用案例如下：

```lua
    local result = Player:SendFriendApply(playerId, playerId)
```

<a id="setcamerapostransformto"></a>
## SetCameraPosTransformTo

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - vec:[**`table`**](global.md#lua_type) 位置坐标（单位：方块）
  - animid:[**`number`**](global.md#lua_type) 缓动枚举(Easing)[**Easing**](global.md#线性变换)
  - time:[**`number`**](global.md#lua_type) 动画时长
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让玩家摄像机插值移动到指定位置
- 具体使用案例如下：

```lua
    local result = Player:SetCameraPosTransformTo(playerId, {x = x, y = y, z = z}, Easing.Linear, 1)
```

<a id="setcamerarottransformto"></a>
## SetCameraRotTransformTo

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - vec:[**`table`**](global.md#lua_type) 角度坐标
  - animid:[**`number`**](global.md#lua_type) 缓动枚举(Easing)[**Easing**](global.md#线性变换)
  - time:[**`number`**](global.md#lua_type) 动画时长
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让玩家摄像机插值旋转到指定角度
- 具体使用案例如下：

```lua
    local result = Player:SetCameraRotTransformTo(playerId, {x = 0, y = 90, z = 0}, Easing.Linear, 1)
```

<a id="setcamerafovtransformto"></a>
## SetCameraFovTransformTo

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - fov:[**`number`**](global.md#lua_type) FOV值
  - animid:[**`number`**](global.md#lua_type) 缓动枚举(Easing)[**Easing**](global.md#线性变换)
  - time:[**`number`**](global.md#lua_type) 动画时长
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让玩家摄像机插值调整到指定FOV
- 具体使用案例如下：

```lua
    local result = Player:SetCameraFovTransformTo(playerId, 60, Easing.Linear, 1)
```

<a id="setcamerapostransformby"></a>
## SetCameraPosTransformBy

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - vec:[**`table`**](global.md#lua_type) 相对当前位置的偏移量
  - animid:[**`number`**](global.md#lua_type) 缓动枚举(Easing)[**Easing**](global.md#线性变换)
  - time:[**`number`**](global.md#lua_type) 动画时长
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 在当前相机位置基础上再移动一段距离，镜头会平滑跟过去；传入的是相对偏移，不是地图上的目标点坐标。
- 具体使用案例如下：

```lua
    local result = Player:SetCameraPosTransformBy(playerId, {x = 1, y = 1, z = 1}, Easing.Linear, 1)
```

<a id="setcamerarottransformby"></a>
## SetCameraRotTransformBy

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - vec:[**`table`**](global.md#lua_type) 相对角度
  - animid:[**`number`**](global.md#lua_type) 缓动枚举(Easing)[**Easing**](global.md#线性变换)
  - time:[**`number`**](global.md#lua_type) 动画时长
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让玩家摄像机按相对角度进行插值旋转
- 具体使用案例如下：

```lua
    local result1 = Player:SetCameraRotTransformBy(playerId, {x = 0, y = 100, z = 0}, Easing.Linear, 1)
```

<a id="setcamerafovtransformby"></a>
## SetCameraFovTransformBy

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - fov:[**`number`**](global.md#lua_type) 相对当前FOV的增减量（非目标FOV）
  - animid:[**`number`**](global.md#lua_type) 缓动枚举(Easing)[**Easing**](global.md#线性变换)
  - time:[**`number`**](global.md#lua_type) 动画时长
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 在当前视野（FOV）基础上再增减一段，平滑过渡；传入的是相对变化量，不是要设成的最终FOV。
- 具体使用案例如下：

```lua
    local result = Player:SetCameraFovTransformBy(playerId, 1, Easing.Linear, 1)
```

<a id="setcameraattrstate"></a>
## SetCameraAttrState

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - attr:[**`number`**](global.md#lua_type) 摄像机属性(CameraModel)[**CameraModel**](global.md#摄像机属性)
  - enable:bool是否启用
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置玩家摄像机属性开关
- 具体使用案例如下：

```lua
    local result = Player:SetCameraAttrState(playerId, CameraModel.MoveFollow, true)
```

<a id="setcamerarotmode"></a>
## SetCameraRotMode

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - attr:[**`number`**](global.md#lua_type) 摄像机旋转模式(CameraRotate)[**CameraRotate**](global.md#摄像机旋转模式)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置玩家摄像机旋转模式
- 具体使用案例如下：

```lua
    local result = Player:SetCameraRotMode(playerId, CameraRotate.AllDir)
```

<a id="setcameramountobj"></a>
## SetCameraMountObj

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - objid:[**`number`**](global.md#lua_type) 挂载对象ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 将玩家摄像机挂载到指定对象
- 具体使用案例如下：

```lua
    local result = Player:SetCameraMountObj(playerId, playerId)
```

<a id="setcameramountpos"></a>
## SetCameraMountPos

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - pos:[**`table`**](global.md#lua_type) 挂载位置坐标
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 将玩家摄像机挂载到指定位置
- 具体使用案例如下：

```lua
    local result = Player:SetCameraMountPos(playerId, {x = x, y = y, z = z})
```

<a id="resetcameraattr"></a>
## ResetCameraAttr

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 重置玩家摄像机到默认状态
- 具体使用案例如下：

```lua
    local result = Player:ResetCameraAttr(playerId)
```

<a id="openboxbypos"></a>
## OpenBoxByPos

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - x:[**`number`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 方块x坐标或坐标table
  - y:[**`number`**](global.md#lua_type) / nil 方块y坐标
  - z:[**`number`**](global.md#lua_type) / nil 方块z坐标
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 打开指定坐标处的箱子
- 具体使用案例如下：

```lua
    local result = Player:OpenBoxByPos(playerId, x, y, z)
```

<a id="getfirstinviter"></a>
## GetFirstInviter

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 被邀请玩家Uin
- 返回值及类型：
  - uin:[**`number`**](global.md#lua_type) / nil 邀请人玩家Uin（失败时回调错误码number）
- 该方法的其他说明： 获取玩家首次邀请人（阻塞接口，触发请求间隔10s）
- 具体使用案例如下：

```lua
    local inviterUin = Player:GetFirstInviter(playerId)
```

<a id="hasfriend"></a>
## HasFriend

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - friendid:[**`number`**](global.md#lua_type) 目标玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功上报
- 该方法的其他说明： 判断目标玩家是否为好友(阻塞接口)
- 具体使用案例如下：

```lua
    local result = Player:HasFriend(playerId, "123456")
```

<a id="getminiviplevel"></a>
## GetMiniVipLevel

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功上报
- 该方法的其他说明： 获取玩家VIP等级
- 具体使用案例如下：

```lua
    local level = Player:GetMiniVipLevel(playerId)
```

<a id="changplayermovetype"></a>
## ChangPlayerMoveType

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
  - moveType:[**`number`**](global.md#lua_type) 移动方式枚举(MoveType)[**MoveType**](global.md#移动方式)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 改变玩家移动方式
- 具体使用案例如下：

```lua
    local result = Player:ChangPlayerMoveType(playerId, MoveType.Flying)
```

<a id="gungetmagazine"></a>
## GunGetMagazine

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) 子弹数
- 该方法的其他说明： 获取当前武器弹匣内剩余子弹数
- 具体使用案例如下：

```lua
    local result = Player:GunGetMagazine(playerId)
```

<a id="playadvertising"></a>
## PlayAdvertising

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - adname:[**`string`**](global.md#lua_type) 广告名称
- 返回值及类型：
  - code:[**`number`**](global.md#lua_type) 执行结果(ErrorCode)[**ErrorCode**](global.md#错误码)
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - adname:[**`string`**](global.md#lua_type) 广告名称
- 该方法的其他说明： 触发器播放广告接口
- 具体使用案例如下：

```lua
    local code, uin, adname = Player:PlayAdvertising(playerId, '测试广告')

    if code == ErrorCode.OK then

        print("广告播放成功")

    else

        print("广告播放失败")

    end
```

<a id="openinnerview"></a>
## OpenInnerView

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
  - iview:[**`number`**](global.md#lua_type) 弹窗类型枚举(InnerPopUpview)[**InnerPopUpview**](global.md#游戏内弹窗界面类型)
  - bopen:bool是否打开
  - data:any / nil 弹窗附加数据（如储物箱需传入位置）
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 控制玩家侧游戏内弹窗显示与隐藏
- 具体使用案例如下：

```lua
    local result = Player:OpenInnerView(playerId, InnerPopUpview.InviteFriend, true)
```

<a id="setitemattaction"></a>
## SetItemAttAction

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具ID或资源ID
  - atttype:[**`number`**](global.md#lua_type) 能力枚举(ItemAbility)[**ItemAbility**](global.md#道具设置枚举)
  - switch:bool是否开启
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置玩家道具能力开关（如是否可掉落，是否可丢弃）
- 具体使用案例如下：

```lua
    local result = Player:SetItemAttAction(playerId, 10025, ItemAbility.Drop, true)
```

<a id="forceopenboxui"></a>
## ForceOpenBoxUI

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) 枚举(WorkStage)[**Stage**](global.md#强制打开工作台枚举)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 强制打开指定箱子/工作台UI
- 具体使用案例如下：

```lua
    local result = Player:ForceOpenBoxUI(playerId, WorkStage.Craft)
```

<a id="itemskillcdenter"></a>
## ItemSkillCDEnter

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具ID或资源ID
  - cd:[**`number`**](global.md#lua_type) / nil 冷却时长
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让指定道具技能进入冷却（可指定CD时长）
- 具体使用案例如下：

```lua
    local result2 = Player:ItemSkillCDEnter(playerId, 12005)
```

<a id="itemskillcddone"></a>
## ItemSkillCDDone

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具ID或资源ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 结束指定道具技能冷却
- 具体使用案例如下：

```lua
    local result4 = Player:ItemSkillCDDone(playerId, 12005)
```

<a id="setgunactionstate"></a>
## SetGunActionState

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - action:[**`number`**](global.md#lua_type) 枪械动作枚举(GunActionBan)[**GunActionBan**](global.md#枪械禁用状态类型)
  - switch:bool是否开启
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 开关玩家枪械相关能力（开火、开镜等，具体项见枚举 GunActionBan）
- 具体使用案例如下：

```lua
    local result = Player:SetGunActionState(playerId, GunActionBan.AimFire, true)
```

<a id="getviewmode"></a>
## GetViewMode

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) / nil 视角模式(ViewPortType)
- 该方法的其他说明： 查询玩家当前视角模式
- 具体使用案例如下：

```lua
    local viewMode = Player:GetViewMode(playerId)
```

<a id="getrevivepoint"></a>
## GetRevivePoint

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID
- 返回值及类型：
  - x:[**`number`**](global.md#lua_type) / nil 方块x
  - y:[**`number`**](global.md#lua_type) / nil 方块y
  - z:[**`number`**](global.md#lua_type) / nil 方块z
  - worldId:[**`number`**](global.md#lua_type) / nil 复活点所在星球ID
- 该方法的其他说明： 获取玩家复活点的方块坐标
- 具体使用案例如下：

```lua
    local reviveX, reviveY, reviveZ,worldId = Player:GetRevivePoint(playerId)
```

<a id="getrentcloudserverowner"></a>
## GetRentCloudServerOwner

- 参数及类型： 无
- 返回值及类型：
  - uin:[**`number`**](global.md#lua_type) / nil 房主玩家Uin
- 该方法的其他说明： 在租赁云房间中取当前房间房主是谁（仅租赁云服生效）
- 具体使用案例如下：

```lua
        local result = Player:GetRentCloudServerOwner()
```

<a id="removeplayer"></a>
## RemovePlayer

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让玩家输掉本局并离开当前对局。
- 具体使用案例如下：

```lua
    local result = Player:RemovePlayer(-1)
```

<a id="getfriendlist"></a>
## GetFriendList

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
  - index:[**`number`**](global.md#lua_type) 起始索引
  - size:[**`number`**](global.md#lua_type) 获取数量
- 返回值及类型：
  - totalnum:[**`number`**](global.md#lua_type) 好友总人数
  - friendlist:[**`table`**](global.md#lua_type) 好友列表{..,{name = string,uin = number,headframe = string,live = bool},...},...}
- 该方法的其他说明： 分页取好友，把总人数和这一页好友信息回给主机。
- 具体使用案例如下：

```lua
    local maxnum, infos = Player:GetFriendList(playerId, 1, 20)

    print("好友最大好友数量",maxnum)

    print("好友信息列表",infos)

    if infos then

        for i = 1, #infos, 1 do

            print("好友昵称",infos[i].name)

            print("好友UIn",infos[i].uin)

            print("好友头像",infos[i].headframe)

            print("是否在线",infos[i].live)

        end

    end
```

<a id="setsettingenable"></a>
## SetSettingEnable

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - itype:[**`number`**](global.md#lua_type) 设置项(GameSetting)[**GameSetting**](global.md#游戏设置类型)
  - enable:bool是否开启
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否生效
- 该方法的其他说明： 改游戏里某项开关（如开镜、镜头抖、自动跳等），并立刻生效到当前局。
- 具体使用案例如下：

```lua
    local result = Player:SetSettingEnable(playerId, GameSetting.CameraShake, false)
```

<a id="setsettingability"></a>
## SetSettingAbility

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - itype:[**`number`**](global.md#lua_type) 设置项(GameSetting)[**GameSetting**](global.md#游戏设置类型)
  - enable:bool是否允许修改
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 允许或禁止玩家在设置界面里改某一项。
- 具体使用案例如下：

```lua
    local result = Player:SetSettingAbility(playerId, GameSetting.CameraShake, false)
```

<a id="rotatemainmodel"></a>
## RotateMainModel

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家Uin
  - yaw:[**`number`**](global.md#lua_type) 水平角
  - pitch:[**`number`**](global.md#lua_type) 俯仰角
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 转动本机玩家模型的朝向，角度会自动限制在合法范围。
- 具体使用案例如下：

```lua
    local yaw = 90  -- 限制范围0~360

    local pitch = 15  -- 限制范围-88 ~ 88

    local result = Player:RotateMainModel(playerId, yaw, pitch)
```

<a id="entergunstate"></a>
## EnterGunState

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - state:[**`number`**](global.md#lua_type) 枪械状态(GunActionState)[**GunActionState**](global.md#枪械状态)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的主要作用： 进入枪械状态
- 具体使用案例如下：

```lua
    local result = Player:EnterGunState(playerId, GunActionState.Fire)
```

<a id="levelgunstate"></a>
## LevelGunState

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家Uin
  - state:[**`number`**](global.md#lua_type) 枪械状态(GunActionState)[**GunActionState**](global.md#枪械状态)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的主要作用： 离开枪械状态
- 具体使用案例如下：

```lua
    local result = Player:LevelGunState(playerId, GunActionState.Fire)
```
