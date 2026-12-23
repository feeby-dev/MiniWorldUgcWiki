> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/customui.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="界面模块管理接口-customui"></a>
# 界面模块管理接口 `CustomUI`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetText(...)](#settext) | 设置文本元件内容 |
| 2 | [SetTexture(...)](#settexture) | 设置元件图案纹理 |
| 3 | [SetSize(...)](#setsize) | 设置元件大小 |
| 4 | [SetFontSize(...)](#setfontsize) | 设置文本元件字体大小 |
| 5 | [SetColor(...)](#setcolor) | 设置元件颜色 |
| 6 | [ShowElement(...)](#showelement) | 显示元件 |
| 7 | [HideElement(...)](#hideelement) | 隐藏元件 |
| 8 | [RotateElement(...)](#rotateelement) | 旋转元件 |
| 9 | [SetAlpha(...)](#setalpha) | 设置透明度 |
| 10 | [SetState(...)](#setstate) | 设置界面状态 |
| 11 | [SetPosition(...)](#setposition) | 设置元件位置 |
| 12 | [SetScale(...)](#setscale) | 设置元件缩放 |
| 13 | [GetItemIcon(...)](#getitemicon) | 获取道具图标 |
| 14 | [GetMonsterObjIcon(...)](#getmonsterobjicon) | 获取生物图标(对象) |
| 15 | [GetMonsterIcon(...)](#getmonstericon) | 获取生物图标(类型) |
| 16 | [GetStatusIcon(...)](#getstatusicon) | 获取状态图标 |
| 17 | [GetBlockIcon(...)](#getblockicon) | 获取方块图标 |
| 18 | [GetRoleIcon(...)](#getroleicon) | 获取角色图标 |
| 19 | [GetRoleHeadIcon(...)](#getroleheadicon) | 获取角色头像图标 |
| 20 | [GetShortcutIcon(...)](#getshortcuticon) | 获取快捷栏图标 |
| 21 | [SmoothMoveTo(...)](#smoothmoveto) | 元件平滑移动到指定位置 |
| 22 | [SmoothMoveBy(...)](#smoothmoveby) | 元件平滑移动相对距离 |
| 23 | [SmoothScaleTo(...)](#smoothscaleto) | 元件平滑缩放到指定尺寸 |
| 24 | [SmoothScaleBy(...)](#smoothscaleby) | 元件平滑改变相对宽高 |
| 25 | [SmoothScaleByEx(...)](#smoothscalebyex) | 元件平滑缩放(扩展) |
| 26 | [SmoothRotateTo(...)](#smoothrotateto) | 元件平滑旋转到指定角度 |
| 27 | [SmoothRotateBy(...)](#smoothrotateby) | 元件平滑旋转相对角度 |
| 28 | [PlayElementAnim(...)](#playelementanim) | 播放元件动画 |
| 29 | [StopAnim(...)](#stopanim) | 停止元件动画 |
| 30 | [SetLoaderModel(...)](#setloadermodel) | 设置装载器模型 |
| 31 | [SetLoaderModelScale(...)](#setloadermodelscale) | 设置装载器模型缩放 |
| 32 | [SetLoaderModelDir(...)](#setloadermodeldir) | 设置装载器模型方向 |
| 33 | [SetLoaderModelPosition(...)](#setloadermodelposition) | 设置装载器模型位置 |
| 34 | [SetLoaderModelAct(...)](#setloadermodelact) | 设置装载器模型动画 |
| 35 | [TurnSliderToPos(...)](#turnslidertopos) | 滑动列表跳转到位置 |
| 36 | [SetSliderDir(...)](#setsliderdir) | 设置滑动列表滑动方式 |
| 37 | [SetSliderBarImg(...)](#setsliderbarimg) | 设置滑动条图案 |
| 38 | [SetRelationPosition(...)](#setrelationposition) | 设置元件相对位置 |
| 39 | [SetRelationSize(...)](#setrelationsize) | 设置元件相对大小 |
| 40 | [CreateElement(...)](#createelement) | 动态创建元件 |
| 41 | [CloneElement(...)](#cloneelement) | 克隆元件 |
| 42 | [ChangeParent(...)](#changeparent) | 修改元件父元件 |
| 43 | [SetProgressBarValue(...)](#setprogressbarvalue) | 设置进度条值 |
| 44 | [GetProgressBarValue(...)](#getprogressbarvalue) | 获取进度条值 |
| 45 | [SetProgressBarResId(...)](#setprogressbarresid) | 设置进度条纹理 |
| 46 | [SmoothChangeProgress(...)](#smoothchangeprogress) | 进度条文本平滑变化 |
| 47 | [SetSpineAnimID(...)](#setspineanimid) | 设置Spine动画ID |
| 48 | [SmoothIncreaseProgress(...)](#smoothincreaseprogress) | 进度条文本平滑变化(增减) |
| 49 | [SetFloatDamageTxt(...)](#setfloatdamagetxt) | 设置浮动伤害文本 |
| 50 | [GetScreenSize(...)](#getscreensize) | 获取屏幕分辨率 |
| 51 | [DeleteElement(...)](#deleteelement) | 删除UI元件 |
| 52 | [SetBeaconBandPos(...)](#setbeaconbandpos) | 设置信标位置 |
| 53 | [SetBeaconObjId(...)](#setbeaconobjid) | 设置信标对象 |
| 54 | [SetBeaconOffset(...)](#setbeaconoffset) | 设置信标偏移 |
| 55 | [SetBeaconClampType(...)](#setbeaconclamptype) | 设置信标限制范围 |
| 56 | [SetBeaconRadius(...)](#setbeaconradius) | 设置信标半径 |
| 57 | [SetBeaconMargin(...)](#setbeaconmargin) | 设置信标矩形范围 |
| 58 | [SetMoveState(...)](#setmovestate) | 元件进入跟随状态 |

<a id="settext"></a>
## SetText

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - text:[**`string`**](global.md#lua_type) 文本内容
  - animid:[**`number`**](global.md#lua_type) 动画ID(可选)
  - time:[**`number`**](global.md#lua_type) 动画时长(可选)
  - mode:[**`number`**](global.md#lua_type) 播放模式(可选)
  -
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定文本元件的内容，可选带动画效果（打字机等）
- 具体使用案例如下：

```lua
    local result = CustomUI:SetText(playerId, uiId, "7482986899365911542-22886_2", "测试文本2")
```

<a id="settexture"></a>
## SetTexture

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - url:[**`string`**](global.md#lua_type) 图片资源ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定元件的图案纹理（使用纹理资源ID）
- 具体使用案例如下：

```lua
    local result = CustomUI:SetTexture(playerId, uiId, "7482986899365911542-22886_3", "0_10103")
```

<a id="setsize"></a>
## SetSize

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - width:[**`number`**](global.md#lua_type) 元件宽度
  - height:[**`number`**](global.md#lua_type) 元件高度
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定元件的尺寸（宽高）
- 具体使用案例如下：

```lua
    local result = CustomUI:SetSize(playerId, uiId, "7482986899365911542-22886_3", 200, 100)
```

<a id="setfontsize"></a>
## SetFontSize

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - size:[**`number`**](global.md#lua_type) 字体大小
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定文本元件的字体大小
- 具体使用案例如下：

```lua
    local result = CustomUI:SetFontSize(playerId, uiId, "7482986899365911542-22886_2", 20)
```

<a id="setcolor"></a>
## SetColor

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - color:[**`number`**](global.md#lua_type) 颜色值(0xFFFFFF)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定元件的颜色
- 具体使用案例如下：

```lua
    local result = CustomUI:SetColor(playerId, uiId, "7482986899365911542-22886_1", "0xf44336")
```

<a id="showelement"></a>
## ShowElement

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - effectid:[**`number`**](global.md#lua_type) 动画ID(可选)
  - time:[**`number`**](global.md#lua_type) 动画时长(可选)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 显示指定元件，可选播放显示动画
- 具体使用案例如下：

```lua
    local result = CustomUI:ShowElement(playerId, uiId, "7482986899365911542-22886_1")
```

<a id="hideelement"></a>
## HideElement

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - effectid:[**`number`**](global.md#lua_type) 动画ID(可选)
  - time:[**`number`**](global.md#lua_type) 动画时长(可选)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 隐藏指定元件，可选播放隐藏动画
- 具体使用案例如下：

```lua
    local result = CustomUI:HideElement(playerId, uiId, "7482986899365911542-22886_1")
```

<a id="rotateelement"></a>
## RotateElement

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - rotate:[**`number`**](global.md#lua_type) 旋转角度
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定元件的旋转角度
- 具体使用案例如下：

```lua
    local result = CustomUI:RotateElement(playerId, uiId, "7482986899365911542-22886_1", 45)
```

<a id="setalpha"></a>
## SetAlpha

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - alpha:[**`number`**](global.md#lua_type) 透明度(0~100)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定元件的透明度
- 具体使用案例如下：

```lua
    local result = CustomUI:SetAlpha(playerId, uiId, "7482986899365911542-22886_1", 50)
```

<a id="setstate"></a>
## SetState

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - pageIndex:[**`string`**](global.md#lua_type) 状态ID
  - easeType:[**`number`**](global.md#lua_type) 缓动类型(Easing)(可选)[**Easing**](global.md#线性变换)
  - time:[**`number`**](global.md#lua_type) 过渡时长(可选)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置界面状态，可指定缓动类型与过渡时长
- 具体使用案例如下：

```lua
    local result = CustomUI:SetState(playerId, uiId, "7482986899365911542-22886-状态2", Easing.Linear, 1)
```

<a id="setposition"></a>
## SetPosition

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - x:[**`number`**](global.md#lua_type) X坐标值
  - y:[**`number`**](global.md#lua_type) Y坐标值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定元件在界面上的坐标位置
- 具体使用案例如下：

```lua
    local result = CustomUI:SetPosition(playerId, uiId, "7482986899365911542-22886_1", 600, 200)
```

<a id="setscale"></a>
## SetScale

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家/对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - x:[**`number`**](global.md#lua_type) X缩放
  - y:[**`number`**](global.md#lua_type) Y缩放
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定元件的缩放比例
- 具体使用案例如下：

```lua
    local result = CustomUI:SetScale(playerId, uiId, "7482986899365911542-22886_1", 2, 2)
```

<a id="getitemicon"></a>
## GetItemIcon

- 参数及类型：
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型ID/预制ID
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 道具图标标识；失败返回""
- 该方法的其他说明： 根据道具类型ID/预制ID获取道具图标
- 具体使用案例如下：

```lua
    local result = CustomUI:GetItemIcon(12005)
```

<a id="getmonsterobjicon"></a>
## GetMonsterObjIcon

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 生物图标标识；无效返回""
- 该方法的其他说明： 根据生物对象ID获取对应的生物图标标识字符串
- 具体使用案例如下：

```lua
    local result = CustomUI:GetMonsterObjIcon(playerId)
```

<a id="getmonstericon"></a>
## GetMonsterIcon

- 参数及类型：
  - actorid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 生物类型ID/预制ID
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 生物图标标识；无效返回""
- 该方法的其他说明： 根据生物类型ID/预制ID生成生物图标标识字符串
- 具体使用案例如下：

```lua
    local result = CustomUI:GetMonsterIcon(playerId)
```

<a id="getstatusicon"></a>
## GetStatusIcon

- 参数及类型：
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 状态ID/预制ID
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 状态图标标识；无效返回""或nil
- 该方法的其他说明： 根据状态ID/预制ID获取状态图标标识字符串
- 具体使用案例如下：

```lua
    local result = CustomUI:GetStatusIcon(4001)
```

<a id="getblockicon"></a>
## GetBlockIcon

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID/预制ID
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 方块图标标识；无效返回""
- 该方法的其他说明： 根据方块类型ID/预制ID生成方块图标标识字符串
- 具体使用案例如下：

```lua
    local result = CustomUI:GetBlockIcon(376)
```

<a id="getroleicon"></a>
## GetRoleIcon

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 角色图标标识；失败返回nil
- 该方法的其他说明： 获取玩家当前角色的图标标识字符串
- 具体使用案例如下：

```lua
    local playerId = Player:GetHostUin()

    local result = CustomUI:GetRoleIcon(playerId)
```

<a id="getroleheadicon"></a>
## GetRoleHeadIcon

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 头像图标标识
- 该方法的其他说明： 根据玩家ID生成默认头像图标标识字符串
- 具体使用案例如下：

```lua
    local playerId = Player:GetHostUin()

    local result = CustomUI:GetRoleHeadIcon(playerId)
```

<a id="getshortcuticon"></a>
## GetShortcutIcon

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - ix:[**`number`**](global.md#lua_type) 快捷栏索引(1-8)
- 返回值及类型：
  - icon:[**`string`**](global.md#lua_type) 道具图标标识；失败返回nil
- 该方法的其他说明： 获取玩家快捷栏指定格子的道具图标标识字符串
- 具体使用案例如下：

```lua
    local playerId = Player:GetHostUin()

    local result = CustomUI:GetShortcutIcon(playerId, 1)
```

<a id="smoothmoveto"></a>
## SmoothMoveTo

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 执行时间(需大于0)
  - x:[**`number`**](global.md#lua_type) X坐标(可选)
  - y:[**`number`**](global.md#lua_type) Y坐标(可选)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让元件在指定时间内平滑移动到绝对坐标位置
- 具体使用案例如下：

```lua
    local result = CustomUI:SmoothMoveTo(playerId, uiId, "7482986899365911542-22886_4", 1, 200, 300)
```

<a id="smoothmoveby"></a>
## SmoothMoveBy

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 执行时间(需大于0)
  - x:[**`number`**](global.md#lua_type) X方向距离
  - y:[**`number`**](global.md#lua_type) Y方向距离
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让元件在指定时间内按相对距离平滑移动
- 具体使用案例如下：

```lua
    local result = CustomUI:SmoothMoveBy(playerId, uiId, "7482986899365911542-22886_1", 1, 100, 100)
```

<a id="smoothscaleto"></a>
## SmoothScaleTo

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 执行时间(需大于0)
  - w:[**`number`**](global.md#lua_type) 宽度(可选)
  - h:[**`number`**](global.md#lua_type) 高度(可选)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让元件在指定时间内平滑改变到指定宽度和高度
- 具体使用案例如下：

```lua
    local result = CustomUI:SmoothScaleTo(playerId, uiId, "7482986899365911542-22886_1", 1, 100, 200)
```

<a id="smoothscaleby"></a>
## SmoothScaleBy

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 执行时间(需大于0)
  - w:[**`number`**](global.md#lua_type) 宽度增量
  - h:[**`number`**](global.md#lua_type) 高度增量
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让元件在指定时间内按相对增量平滑改变宽度和高度
- 具体使用案例如下：

```lua
    local result = CustomUI:SmoothScaleBy(playerId, uiId, "7482986899365911542-22886_1", 1, 30, 20)
```

<a id="smoothscalebyex"></a>
## SmoothScaleByEx

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 执行时间(需大于0)
  - x:[**`number`**](global.md#lua_type) X缩放值
  - y:[**`number`**](global.md#lua_type) Y缩放值
  - delayTime:[**`number`**](global.md#lua_type) 延迟时间(可选)
  - easeType:[**`number`**](global.md#lua_type) 缓动枚举(Easing,可选)[**Easing**](global.md#线性变换)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让元件在指定时间内平滑改变相对缩放大小（子节点也会改变大小）<1.47+>
- 具体使用案例如下：

```lua
    local result = CustomUI:SmoothScaleByEx(playerId, uiId, "7482986899365911542-22886_1", 5, 3, 3)
```

<a id="smoothrotateto"></a>
## SmoothRotateTo

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 执行时间(需大于0)
  - angle:[**`number`**](global.md#lua_type) 角度值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让元件在指定时间内平滑旋转到指定角度
- 具体使用案例如下：

```lua
    local result = CustomUI:SmoothRotateTo(playerId, uiId, "7482986899365911542-22886_1", 1, 45)
```

<a id="smoothrotateby"></a>
## SmoothRotateBy

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 执行时间(需大于0)
  - angle:[**`number`**](global.md#lua_type) 角度增量
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让元件在指定时间内按相对角度平滑旋转
- 具体使用案例如下：

```lua
    local result = CustomUI:SmoothRotateBy(playerId, uiId, "7482986899365911542-22886_1", 1, 20)
```

<a id="playelementanim"></a>
## PlayElementAnim

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - animid:[**`number`**](global.md#lua_type) 动画ID
  - time:[**`number`**](global.md#lua_type) 单次执行时间(需大于0)
  - mode:[**`number`**](global.md#lua_type) 播放模式(ViedoPlayMode)[**ViedoPlayMode**](global.md#显示板视频播放模式)
  - easetype:[**`number`**](global.md#lua_type) 缓动类型(Easing,可选)[**Easing**](global.md#线性变换)
  - delaytime:[**`number`**](global.md#lua_type) 延迟播放时间(可选)
  - endvalue:[**`number`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 动画结束值(可选)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 播放元件动画（动效/缓动/延迟等参数按配置生效）
- 具体使用案例如下：

```lua
    local result = CustomUI:PlayElementAnim(playerId, uiId, "7482986899365911542-22886_1", 30007, 1, ViedoPlayMode.Once)
```

<a id="stopanim"></a>
## StopAnim

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - itype:[**`number`**](global.md#lua_type) 停止类型(0全部/1指定元件)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 停止元件动画（可停止全部动效或指定元件动效）
- 具体使用案例如下：

```lua
    local result = CustomUI:StopAnim(playerId, uiId, "7482986899365911542-22886_1", 0)
```

<a id="setloadermodel"></a>
## SetLoaderModel

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - modleName:[**`string`**](global.md#lua_type) 模型名称(如ItemInstance_xxx/avator_xxx等)[**stance**](global.md#视野距离)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置装载器元件显示的模型（支持按约定格式解析模型来源）
- 具体使用案例如下：

```lua
    local result = CustomUI:SetLoaderModel(playerId, uiId, "7482986899365911542-22886_5", "mob_3419")
```

<a id="setloadermodelscale"></a>
## SetLoaderModelScale

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - modlescale:[**`number`**](global.md#lua_type) 缩放大小
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置装载器元件模型缩放大小
- 具体使用案例如下：

```lua
    local result = CustomUI:SetLoaderModelScale(playerId, uiId, "7482986899365911542-22886_5", 1.5)
```

<a id="setloadermodeldir"></a>
## SetLoaderModelDir

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - yaw:[**`number`**](global.md#lua_type) 水平角度(角度制)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置装载器元件模型的水平旋转角度
- 具体使用案例如下：

```lua
    local result = CustomUI:SetLoaderModelDir(playerId, uiId, "7482986899365911542-22886_5", 90)
```

<a id="setloadermodelposition"></a>
## SetLoaderModelPosition

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - x:[**`number`**](global.md#lua_type) x坐标
  - y:[**`number`**](global.md#lua_type) y坐标
  - z:[**`number`**](global.md#lua_type) z坐标
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置装载器元件模型的位置坐标
- 具体使用案例如下：

```lua
    local result = CustomUI:SetLoaderModelPosition(playerId, uiId, "7482986899365911542-22886_5", 100, 200, 300)
```

<a id="setloadermodelact"></a>
## SetLoaderModelAct

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - animid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 动画ID
  - playmode:[**`number`**](global.md#lua_type) 播放模式(AnimMode)[**AnimMode**](global.md#动作播放方式)
  - speed:[**`number`**](global.md#lua_type) 播放速度(0~1)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置装载器元件模型播放的动画
- 具体使用案例如下：

```lua
    local result = CustomUI:SetLoaderModelAct(playerId, uiId, "7482986899365911542-22886_5", "100100", AnimMode.Default, 1)
```

<a id="turnslidertopos"></a>
## TurnSliderToPos

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - x:[**`number`**](global.md#lua_type) X坐标值
  - y:[**`number`**](global.md#lua_type) Y坐标值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让滑动列表跳转到指定坐标位置
- 具体使用案例如下：

```lua
    local result = CustomUI:TurnSliderToPos(playerId, uiId, "7482986899365911542-22886_6", 0, 50)
```

<a id="setsliderdir"></a>
## SetSliderDir

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - dir:[**`number`**](global.md#lua_type) 滑动方式(0仅左右/1仅上下/2自由滑动)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置滑动列表的滑动方向限制
- 具体使用案例如下：

```lua
    local result = CustomUI:SetSliderDir(playerId, uiId, "7482986899365911542-22886_6", 1)
```

<a id="setsliderbarimg"></a>
## SetSliderBarImg

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - url:[**`string`**](global.md#lua_type) 图片资源ID/链接
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置滑动条/滑动列表滑块的图案资源
- 具体使用案例如下：

```lua
    local result = CustomUI:SetSliderBarImg(playerId, uiId, "7482986899365911542-22886_6", 10100)
```

<a id="setrelationposition"></a>
## SetRelationPosition

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - v:[**`number`**](global.md#lua_type) 水平偏移枚举(HorizontalOffset)[**HorizontalOffset**](global.md#水平偏移)
  - xOffset:[**`number`**](global.md#lua_type) X偏移值
  - xUnits:[**`number`**](global.md#lua_type) 单位枚举(PixelUnits)[**PixelUnits**](global.md#像素单位)
  - h:[**`number`**](global.md#lua_type) 垂直偏移枚举(VerticalOffset)[**VerticalOffset**](global.md#垂直偏移)
  - yOffset:[**`number`**](global.md#lua_type) Y偏移值
  - yUnits:[**`number`**](global.md#lua_type) 单位枚举(PixelUnits)[**PixelUnits**](global.md#像素单位)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置元件相对锚点/单位的偏移位置
- 具体使用案例如下：

```lua
    local result = CustomUI:SetRelationPosition(playerId, uiId, elementId, HorizontalOffset.Left, 10, PixelUnits.Percentage, VerticalOffset.Top, 10, PixelUnits.Percentage)
```

<a id="setrelationsize"></a>
## SetRelationSize

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - width:[**`number`**](global.md#lua_type) 宽度值
  - widthUnits:[**`number`**](global.md#lua_type) 单位枚举(PixelUnits)[**PixelUnits**](global.md#像素单位)
  - height:[**`number`**](global.md#lua_type) 高度值
  - heightUnits:[**`number`**](global.md#lua_type) 单位枚举(PixelUnits)[**PixelUnits**](global.md#像素单位)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置元件相对单位的宽高大小
- 具体使用案例如下：

```lua
    local result = CustomUI:SetRelationSize(playerId, uiId, elementId, 100, PixelUnits.Percentage, 100, PixelUnits.Percentage)
```

<a id="createelement"></a>
## CreateElement

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementType:[**`number`**](global.md#lua_type) 元件类型枚举(ElementType)[**ElementType**](global.md#元件类型)
- 返回值及类型：
  - elementid:[**`string`**](global.md#lua_type) 新建元件ID；失败返回nil/false
- 该方法的其他说明： 动态创建元件并返回新元件ID，创建元件的子节点用 A.B 操作。
- 具体使用案例如下：

```lua
    local result = CustomUI:CreateElement(playerId, uiId, ElementType.Texture)
```

<a id="cloneelement"></a>
## CloneElement

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 被克隆元件ID
- 返回值及类型：
  - elementid:[**`string`**](global.md#lua_type) 克隆元件ID；失败返回nil/false
- 该方法的其他说明： 克隆指定元件，并返回克隆后的新元件ID
- 具体使用案例如下：

```lua
    local result = CustomUI:CloneElement(playerId, uiId, "7482986899365911542-22886_7")
```

<a id="changeparent"></a>
## ChangeParent

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - parentElementid:[**`string`**](global.md#lua_type) 父元件ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 修改元件的父元件（调整层级结构）
- 具体使用案例如下：

```lua
    local result = CustomUI:ChangeParent(playerId, uiId, "7482986899365911542-22886_7", "7482986899365911542-22886_1")
```

<a id="setprogressbarvalue"></a>
## SetProgressBarValue

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - itype:[**`number`**](global.md#lua_type) 类型枚举(ProgressVal)[**ProgressVal**](global.md#进度值类型)
  - value:[**`number`**](global.md#lua_type) 设定值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置进度条元件的数值（最小/最大/当前等，按类型枚举生效）
- 具体使用案例如下：

```lua
    local result = CustomUI:SetProgressBarValue(playerId, uiId, "7482986899365911542-22886_7", ProgressVal.Current, 100)
```

<a id="getprogressbarvalue"></a>
## GetProgressBarValue

- 参数及类型：
  - reportid:[**`number`**](global.md#lua_type) 上报ID
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否上报成功
- 该方法的其他说明： 获取进度条元件的最小值/最大值/当前值，并通过reportid上报给主机
- 具体使用案例如下：

```lua
    local minValue, maxValue, currentValue = CustomUI:GetProgressBarValue(playerId, uiId, elementId)
```

<a id="setprogressbarresid"></a>
## SetProgressBarResId

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - itype:[**`number`**](global.md#lua_type) 类型枚举(ProgressImg)[**ProgressImg**](global.md#进度图案)
  - url:[**`string`**](global.md#lua_type) 图片资源ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置进度条元件的纹理资源（背景/进度等，按类型枚举生效）
- 具体使用案例如下：

```lua
    local result = CustomUI:SetProgressBarResId(playerId, uiId, "7482986899365911542-22886_7", ProgressImg.Background, 10100)
```

<a id="smoothchangeprogress"></a>
## SmoothChangeProgress

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - bval:[**`number`**](global.md#lua_type) 开始值
  - eval:[**`number`**](global.md#lua_type) 结束值
  - time:[**`number`**](global.md#lua_type) 执行时间
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否触发成功(无显式返回值时为nil)
- 该方法的其他说明： 让进度条文本在指定时间内从起始值平滑变化到结束值
- 具体使用案例如下：

```lua
    --进度条2s内从3变化到50

    local result = CustomUI:SmoothChangeProgress(playerId, uiId, elementId, 3, 50, 2)
```

<a id="setspineanimid"></a>
## SetSpineAnimID

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - animid:[**`number`**](global.md#lua_type) 内置动画ID
  - animindex:[**`number`**](global.md#lua_type) 动画序列
  - playmode:[**`number`**](global.md#lua_type) 播放模式(ViedoPlayMode)[**ViedoPlayMode**](global.md#显示板视频播放模式)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置动画元件的动画ID/序列/播放模式
- 具体使用案例如下：

```lua
    local result = CustomUI:SetSpineAnimID(playerId, uiId, "7482986899365911542-22886_4", 10052, 1, ViedoPlayMode.Repeat)
```

<a id="smoothincreaseprogress"></a>
## SmoothIncreaseProgress

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - time:[**`number`**](global.md#lua_type) 时长
  - ptype:[**`number`**](global.md#lua_type) 类型(1增加/2减小/3变化至)
  - value:[**`number`**](global.md#lua_type) 变化值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 让进度条文本在指定时间内按类型平滑变化（增加/减少/变化至）
- 具体使用案例如下：

```lua
    --进度条3s增加50

    local result = CustomUI:SmoothIncreaseProgress(playerId, uiId, "7482986899365911542-22886_7", 3, 1, 50)
```

<a id="setfloatdamagetxt"></a>
## SetFloatDamageTxt

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - objid:[**`number`**](global.md#lua_type) 对象ID
  - text:[**`string`**](global.md#lua_type) 文本
  - color:[**`number`**](global.md#lua_type) 颜色(可选)
  - offsetx:[**`number`**](global.md#lua_type) X偏移(可选)
  - offsety:[**`number`**](global.md#lua_type) Y偏移(可选)
  - movex:[**`number`**](global.md#lua_type) 移动X(可选)
  - movey:[**`number`**](global.md#lua_type) 移动Y(可选)
  - showtime:[**`number`**](global.md#lua_type) 显示时长(可选)
  - movex2:[**`number`**](global.md#lua_type) 移动X2(可选)
  - movey2:[**`number`**](global.md#lua_type) 移动Y2(可选)
  - showtime2:[**`number`**](global.md#lua_type) 显示时长2(可选)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 在对象屏幕坐标附近显示浮动伤害文本，并按参数播放移动/渐隐效果
- 具体使用案例如下：

```lua
    local result = CustomUI:SetFloatDamageTxt(playerId, "7482986899365911542-22886_2", playerId, "test", 0xffffff, nil, nil, nil, nil, 1, nil, nil, 1)
```

<a id="getscreensize"></a>
## GetScreenSize

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
- 返回值及类型：
  - Width:[**`number`**](global.md#lua_type) 屏幕宽度
  - Height:[**`number`**](global.md#lua_type) 屏幕高度
- 该方法的其他说明： 获取客机屏幕分辨率
- 具体使用案例如下：

```lua
    local width, height = CustomUI:GetScreenSize(playerId)
```

<a id="deleteelement"></a>
## DeleteElement

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否删除成功
- 该方法的其他说明： 删除UI元件
- 具体使用案例如下：

```lua
    local result = CustomUI:DeleteElement(playerId, uiId, "7482986899365911542-22886_7")
```

<a id="setbeaconbandpos"></a>
## SetBeaconBandPos

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - bandPosX:[**`number`**](global.md#lua_type) x坐标
  - bandPosY:[**`number`**](global.md#lua_type) y坐标
  - bandPosZ:[**`number`**](global.md#lua_type) z坐标
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置信标绑定位置坐标
- 具体使用案例如下：

```lua
    local result = CustomUI:SetBeaconBandPos(playerId, "7482986899365911542-22886_8", 0, 0, 0)
```

<a id="setbeaconobjid"></a>
## SetBeaconObjId

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - objId:[**`number`**](global.md#lua_type) 对象ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置信标绑定的对象ID
- 具体使用案例如下：

```lua
    local result = CustomUI:SetBeaconObjId(playerId, "7482986899365911542-22886_8", playerId)
```

<a id="setbeaconoffset"></a>
## SetBeaconOffset

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - offsetX:[**`number`**](global.md#lua_type) x偏移
  - offsetY:[**`number`**](global.md#lua_type) y偏移
  - offsetZ:[**`number`**](global.md#lua_type) z偏移
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置信标偏移量
- 具体使用案例如下：

```lua
    local result = CustomUI:SetBeaconOffset(playerId, "7482986899365911542-22886_8", 0, 0, 0)
```

<a id="setbeaconclamptype"></a>
## SetBeaconClampType

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - clampRange:[**`number`**](global.md#lua_type) 限制类型
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置信标限制范围类型
- 具体使用案例如下：

```lua
    local result = CustomUI:SetBeaconClampType(playerId, "7482986899365911542-22886_8", BeaconClampType.Rectangle)
```

<a id="setbeaconradius"></a>
## SetBeaconRadius

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - radius:[**`number`**](global.md#lua_type) 半径
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置信标显示半径
- 具体使用案例如下：

```lua
    local result = CustomUI:SetBeaconRadius(playerId, "7482986899365911542-22886_8", 128)
```

<a id="setbeaconmargin"></a>
## SetBeaconMargin

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - horizontalMargin:[**`number`**](global.md#lua_type) 水平边距
  - verticalMargin:[**`number`**](global.md#lua_type) 垂直边距
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置信标矩形限制范围
- 具体使用案例如下：

```lua
    local result = CustomUI:SetBeaconMargin(playerId, "7482986899365911542-22886_8", 128, 128)
```

<a id="setmovestate"></a>
## SetMoveState

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家ID
  - uiid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) UI标识（string为2DUI界面ID，number为挂载显示板组件且内容为自定义UI的对象ID）
  - elementid:[**`string`**](global.md#lua_type) 元件ID
  - state:[**`boolean`**](global.md#lua_type) 是否跟随，关闭后保留当前位置
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置元件跟随目标客户端的鼠标或下一个新触点
- 具体使用案例如下：

```lua
    local enableResult = CustomUI:SetMoveState(playerId, uiId, elementId, true)
```
