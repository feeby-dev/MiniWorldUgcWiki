> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/displayboard.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="显示板模块管理接口-displayboard"></a>
# 显示板模块管理接口 `DisplayBoard`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetText(...)](#settext) | 设置显示板文本 |
| 2 | [GetText(...)](#gettext) | 获取显示板文本 |
| 3 | [SetImage(...)](#setimage) | 设置显示板图片 |
| 4 | [GetImage(...)](#getimage) | 获取显示板图片 |
| 5 | [SetNumberAttr(...)](#setnumberattr) | 设置显示板数值属性 |
| 6 | [GetNumberAttr(...)](#getnumberattr) | 获取显示板数值属性 |
| 7 | [SetColor(...)](#setcolor) | 设置显示板颜色 |
| 8 | [GetColor(...)](#getcolor) | 获取显示板颜色 |
| 9 | [SmoothChangeAttr(...)](#smoothchangeattr) | 平滑修改显示板属性 |
| 10 | [GenTxtBoardCfg(...)](#gentxtboardcfg) | 生成文字显示板配置 |
| 11 | [GenImgBoardCfg(...)](#genimgboardcfg) | 生成图片显示板配置 |
| 12 | [GenProgressBoardCfg(...)](#genprogressboardcfg) | 生成进度条显示板配置 |
| 13 | [GenCustomUIBoardCfg(...)](#gencustomuiboardcfg) | 生成自定义UI显示板配置 |
| 14 | [SetVisible(...)](#setvisible) | 设置显示板可见性 |
| 15 | [CreateByPos(...)](#createbypos) | 创建显示板 |
| 16 | [ReplaceByCfg(...)](#replacebycfg) | 替换显示板配置 |
| 17 | [IsVisible(...)](#isvisible) | 获取显示板可见性 |
| 18 | [GetType(...)](#gettype) | 获取显示板类型 |
| 19 | [GetInterface(...)](#getinterface) | 获取显示板界面 |

<a id="settext"></a>
## SetText

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（0表示全局设置，非0表示指定玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - text:[**`string`**](global.md#lua_type) 文本内容
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 为全局或指定玩家设置显示板的文本内容
- 具体使用案例如下：

```lua
    local result = DisplayBoard:SetText(playerId, displayboardid, "显示板设置的新文本")
```

<a id="gettext"></a>
## GetText

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（必须为非0的有效玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
- 返回值及类型：
  - txt:[**`string`**](global.md#lua_type) 文本内容；获取失败时返回nil
- 该方法的其他说明： 获取指定玩家看到的显示板文本内容
- 具体使用案例如下：

```lua
    local result = DisplayBoard:GetText(playerId, displayboardid)
```

<a id="setimage"></a>
## SetImage

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（0表示全局设置，非0表示指定玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - property:[**`number`**](global.md#lua_type) 图片属性(DisplayBoardImgAttr)[**DisplayBoardImgAttr**](global.md#显示板图片属性)
  - image:[**`string`**](global.md#lua_type) 图片资源ID或路径
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 为全局或指定玩家设置显示板的图片资源
- 具体使用案例如下：

```lua
    local setResult = DisplayBoard:SetImage(playerId, displayboardid, DisplayBoardImgAttr.Image, "0_10104")
```

<a id="getimage"></a>
## GetImage

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（必须为非0的有效玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - property:[**`number`**](global.md#lua_type) 图片属性(DisplayBoardImgAttr)[**DisplayBoardImgAttr**](global.md#显示板图片属性)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil
- 该方法的其他说明： 获取指定玩家看到的显示板图片资源，并通过reportid异步回传
- 具体使用案例如下：

```lua
    local result = DisplayBoard:GetImage(playerId, displayboardid, DisplayBoardImgAttr.Image)
```

<a id="setnumberattr"></a>
## SetNumberAttr

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（0表示全局设置，非0表示指定玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - property:[**`number`**](global.md#lua_type) 数值属性(DisplayBoardNumAttr)[**DisplayBoardNumAttr**](global.md#显示板数值属性)
  - value:[**`number`**](global.md#lua_type) 属性值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 为全局或指定玩家设置显示板的数值属性
- 具体使用案例如下：

```lua
    local barMinResult = DisplayBoard:SetNumberAttr(playerId, displayboardid, DisplayBoardNumAttr.ProgressMinVal, 10)

    local barMaxResult = DisplayBoard:SetNumberAttr(playerId, displayboardid, DisplayBoardNumAttr.ProgressMaxVal, 200)

    local barCurrentResult = DisplayBoard:SetNumberAttr(playerId, displayboardid, DisplayBoardNumAttr.ProgressCurVal, 20)
```

<a id="getnumberattr"></a>
## GetNumberAttr

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（必须为非0的有效玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - property:[**`number`**](global.md#lua_type) 数值属性(DisplayBoardNumAttr)[**DisplayBoardNumAttr**](global.md#显示板数值属性)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil
- 该方法的其他说明： 获取指定玩家看到的显示板数值属性，并通过reportid异步回传
- 具体使用案例如下：

```lua
    local result = DisplayBoard:GetNumberAttr(playerId, displayboardid, DisplayBoardNumAttr.ProgressCurVal)
```

<a id="setcolor"></a>
## SetColor

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（0表示全局设置，非0表示指定玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - property:[**`number`**](global.md#lua_type) 颜色属性(DisplayBoardColorAttr)[**DisplayBoardColorAttr**](global.md#显示板颜色属性)
  - color:any颜色值(数值、十六进制字符串或RGB表)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 为全局或指定玩家设置显示板的颜色属性
- 具体使用案例如下：

```lua
    local backgroundResult = DisplayBoard:SetColor(playerId, displayboardid, DisplayBoardColorAttr.Background, 0x102030)

    local allResult = DisplayBoard:SetColor(playerId, displayboardid, DisplayBoardColorAttr.All, 0x405060)

    local textResult = DisplayBoard:SetColor(playerId, displayboardid, DisplayBoardColorAttr.Text, 0xFF0000)
```

<a id="getcolor"></a>
## GetColor

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（必须为非0的有效玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - property:[**`number`**](global.md#lua_type) 颜色属性(DisplayBoardColorAttr)[**DisplayBoardColorAttr**](global.md#显示板颜色属性)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil
- 该方法的其他说明： 获取指定玩家看到的显示板颜色属性，并通过reportid异步回传
- 具体使用案例如下：

```lua
    local result = DisplayBoard:GetColor(playerId, displayboardid, DisplayBoardColorAttr.Text)
```

<a id="smoothchangeattr"></a>
## SmoothChangeAttr

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（0表示全局设置，非0表示指定玩家）
  - objid:[**`number`**](global.md#lua_type) 显示板对象ID
  - property:[**`number`**](global.md#lua_type) 数值属性(DisplayBoardNumAttr)[**DisplayBoardNumAttr**](global.md#显示板数值属性)
  - time:[**`number`**](global.md#lua_type) 过渡时长
  - ptype:[**`number`**](global.md#lua_type) 变化类型(1增加、2减少、其他为设置目标值)
  - value:[**`number`**](global.md#lua_type) 目标值或变化量
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否开始平滑修改成功
- 该方法的其他说明： 为全局或指定玩家平滑修改显示板数值属性
- 具体使用案例如下：

```lua
    local progressResult = DisplayBoard:SmoothChangeAttr(

        playerId, displayboardid, DisplayBoardNumAttr.ProgressCurVal, 2, 3, 66)

    local allAlphaResult = DisplayBoard:SmoothChangeAttr(

        playerId, displayboardid, DisplayBoardNumAttr.AllAlpha, 2, 3, 80)

    local backgroundAlphaResult = DisplayBoard:SmoothChangeAttr(

        playerId, displayboardid, DisplayBoardNumAttr.BackgroundAlpha, 2, 3, 60)

    local lightResult = DisplayBoard:SmoothChangeAttr(

        playerId, displayboardid, DisplayBoardNumAttr.Light, 2, 3, 2)
```

<a id="gentxtboardcfg"></a>
## GenTxtBoardCfg

- 参数及类型：
  - txt:[**`string`**](global.md#lua_type) 文本内容
  - autoSize:[**`number`**](global.md#lua_type) 是否自动缩放文字(DisplayBoardAutoSize)[**DisplayBoardAutoSize**](global.md#显示板文字自动大小)
  - fontSize:[**`number`**](global.md#lua_type) 字体大小
  - color:any文字颜色(数值、十六进制字符串或RGB表)
  - richText:[**`boolean`**](global.md#lua_type) 是否启用富文本
- 返回值及类型：
  - cfg:[**`table`**](global.md#lua_type) 可传入CreateByPos或ReplaceByCfg的显示板配置
- 该方法的其他说明： 生成文字显示板配置
- 具体使用案例如下：

```lua
    local cfg = DisplayBoard:GenTxtBoardCfg("DisplayBoardAutoTestText", false, 24, 0xE6F2FF, true)
```

<a id="genimgboardcfg"></a>
## GenImgBoardCfg

- 参数及类型：
  - image:[**`string`**](global.md#lua_type) 图片资源ID或路径
  - fillMode:[**`number`**](global.md#lua_type) 图片填充方式(ImageFillType)[**ImageFillType**](global.md#UI图片填充方式)
- 返回值及类型：
  - cfg:[**`table`**](global.md#lua_type) 可传入CreateByPos或ReplaceByCfg的显示板配置
- 该方法的其他说明： 生成图片显示板配置
- 具体使用案例如下：

```lua
    local cfg = DisplayBoard:GenImgBoardCfg("0_10103", 1)
```

<a id="genprogressboardcfg"></a>
## GenProgressBoardCfg

- 参数及类型：
  - minVal:[**`number`**](global.md#lua_type) 最小值
  - maxVal:[**`number`**](global.md#lua_type) 最大值
  - curVal:[**`number`**](global.md#lua_type) 当前值
  - progressColor:any进度颜色
  - progressBgColor:any进度背景颜色
  - progressBgColorType:[**`number`**](global.md#lua_type) 进度条类型(UIProgressType)[**UIProgressType**](global.md#显示板进度条类型)
  - direction:[**`number`**](global.md#lua_type) UI进度条方向(UIBarProgressDirection或UIRowProgressDirection)[**UIBarProgressDirection**](global.md#UI进度条方向)
- 返回值及类型：
  - cfg:[**`table`**](global.md#lua_type) 可传入CreateByPos或ReplaceByCfg的显示板配置
- 该方法的其他说明： 生成进度条显示板配置
- 具体使用案例如下：

```lua
    local barCfg = DisplayBoard:GenProgressBoardCfg(10, 100, 50, 0x00FF00, 0x202020, 0, 1)

    local ringCfg = DisplayBoard:GenProgressBoardCfg(0, 100, 50, 0x00FF00, 0x202020, 1, 2)
```

<a id="gencustomuiboardcfg"></a>
## GenCustomUIBoardCfg

- 参数及类型：
  - CustomUi:[**`string`**](global.md#lua_type) 自定义UI工程ID
- 返回值及类型：
  - cfg:[**`table`**](global.md#lua_type) 可传入CreateByPos或ReplaceByCfg的显示板配置
- 该方法的其他说明： 生成自定义UI显示板配置
- 具体使用案例如下：

```lua
    local cfg = DisplayBoard:GenCustomUIBoardCfg("DisplayBoardAutoTestUI")
```

<a id="setvisible"></a>
## SetVisible

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（0表示全局设置，非0表示指定玩家）
  - objid:[**`number`**](global.md#lua_type) 显示板对象ID
  - visible:[**`boolean`**](global.md#lua_type) 是否显示
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 为全局或指定玩家设置显示板是否可见
- 具体使用案例如下：

```lua
    local result = DisplayBoard:SetVisible(playerId, displayboardid, false)
```

<a id="createbypos"></a>
## CreateByPos

- 参数及类型：
  - pos:table:创建位置{x:number,y:number,z:number}
  - cfg:[**`table`**](global.md#lua_type) 显示板配置
  - offset:table:显示板相对偏移（米）{x:number,y:number,z:number}
  - rot:table:显示板相对旋转（度）{x:number,y:number,z:number}
  - absoluteScale:table:显示板绝对世界缩放{x:number,y:number,z:number}
- 返回值及类型：
  - objId:[**`number`**](global.md#lua_type) 创建的显示板对象ID；创建或应用配置失败时返回nil
- 该方法的其他说明： 在指定位置创建显示板
- 具体使用案例如下：

```lua
    --cfg 是GenXXX相关的接口的返回值 比如 local cfg = DisplayBoard:GenTxtBoardCfg()

    local objId = DisplayBoard:CreateByPos(

        {x = x + 2, y = y + 1, z = z + 2}, cfg,

        {x = 0, y = 0, z = 0}, {x = 0, y = 0, z = 0},

        {x = 1, y = 1, z = 1})
```

<a id="replacebycfg"></a>
## ReplaceByCfg

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（0表示全局设置，非0表示指定玩家）
  - objId:[**`number`**](global.md#lua_type) 显示板对象ID
  - cfg:[**`table`**](global.md#lua_type) 显示板配置
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否替换成功
- 该方法的其他说明： 为全局或指定玩家替换显示板的内容与属性
- 具体使用案例如下：

```lua
    local result = DisplayBoard:ReplaceByCfg(playerId, targetobjid, DisplayBoard:GenTxtBoardCfg("DisplayBoardReplacedText", false, 24, 0xFFFFFF, false))
```

<a id="isvisible"></a>
## IsVisible

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（必须为非0的有效玩家）
  - objid:[**`number`**](global.md#lua_type) 显示板对象ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil
- 该方法的其他说明： 获取指定玩家看到的显示板当前可见状态
- 具体使用案例如下：

```lua
    local result = DisplayBoard:IsVisible(playerId, displayboardid)
```

<a id="gettype"></a>
## GetType

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（必须为非0的有效玩家）
  - objid:[**`number`**](global.md#lua_type) 显示板对象ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil
- 该方法的其他说明： 获取指定玩家看到的显示板内容类型
- 具体使用案例如下：

```lua
    local result = DisplayBoard:GetType(playerId, displayboardid)
```

<a id="getinterface"></a>
## GetInterface

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID（必须为非0的有效玩家）
  - objid:[**`number`**](global.md#lua_type) 显示板对象ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否发起查询成功；查询结果通过DataSycMgr回传，失败时回传nil
- 该方法的其他说明： 获取指定玩家看到的显示板界面
- 具体使用案例如下：

```lua
    local result = DisplayBoard:GetInterface(playerId, displayboardid)
```
