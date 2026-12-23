> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/introduction/componentattr.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="组件属性"></a>
# 组件属性

| 序号 | 属性名 | 属性描述 |
|---|---|---|
| 1 | [Mini.Number](#mini-number) | 数值 |
| 2 | [Mini.String](#mini-string) | 字符串 |
| 3 | [Mini.Bool](#mini-bool) | 布尔值 |
| 4 | [Mini.Color](#mini-color) | 颜色 |
| 5 | [Mini.Vec3](#mini-vec3) | 位置 |
| 6 | [Mini.MobType](#mini-mobtype) | 生物类型 |
| 7 | [Mini.Block](#mini-block) | 方块类型 |
| 8 | [Mini.Item](#mini-item) | 道具类型 |
| 9 | [Mini.Effect](#mini-effect) | 特效类型 |
| 10 | [Mini.Picture](#mini-picture) | 图片 |
| 11 | [Mini.Buff](#mini-buff) | 状态 |
| 12 | [Mini.Sound](#mini-sound) | 音效 |
| 13 | [Mini.Model](#mini-model) | 外观 |

以下是类型特殊详细说明：

<a id="mini-number"></a>
## Mini.Number

- 参数及类型：
  - number:[**`number`**](../apis/global.md#lua原生数据类型)数值
- 属性配置举例：

```lua
{
	type = Mini.Number,-- 类型
	default = 100,-- 默认值
	displayName = "数字",-- 属性别名
	sort = 1, -- 属性排序
	minValue = -1000, -- 最小值
	maxValue = 1000,-- 最大值
	format = "%.0f米",  -- 单位，可不填 %.0f 整数, %.1f 一位小数
	style = ComponentUIStyle.NumberSlider,--属性控件样式滑动条
	-- tips = "这是一个脚本组件的数值属性变量",
	-- stride =1, --步长
},
```

- 数值属性style样式介绍
  | 样式枚举 | 说明 | 效果图例 |
  |---|---|---|
  | ComponentUIStyle.NumberSlider | 滑动条 | ![滑动条](http://ws-mdownload.mini1.cn/party/20261022190900.png) |
  | ComponentUIStyle.NumberButton | 按钮 | ![按钮](http://ws-mdownload.mini1.cn/party/20261022190805.png) |
  | ComponentUIStyle.NumberOnlyInput | 输入框 | ![输入框](http://ws-mdownload.mini1.cn/party/20261022190833.png) |

<a id="mini-string"></a>
## Mini.String

- 参数及类型：
  - string:[**`string`**](../apis/global.md#lua原生数据类型)字符串
- 属性配置举例：

```lua
{
	type = Mini.String,-- 类型
	default = "您好！",-- 默认值
	displayName = "字符串",-- 属性别名
	sort = 1, -- 属性排序
	multiLine = false, -- 是否多行
	maxLength = 10, -- 最多10个字符
	-- tips = "属性作用提示",
},
```

<a id="mini-bool"></a>
## Mini.Bool

- 参数及类型：
  - bool:[**`boolean`**](../apis/global.md#lua原生数据类型)布尔值
- 属性配置举例：

```lua
{
	type = Mini.Bool,-- 类型
	default = true,-- 默认值
	displayName = "布尔值",-- 属性别名
	sort = 1, -- 属性排序
	-- tips = "属性作用提示",
},
```

<a id="mini-color"></a>
## Mini.Color

- 参数及类型：
  - color: number,string 16进制颜色值或字符串
- 属性配置举例：

```lua
{
	type = Mini.Color,-- 类型
	default = 0xFFFFFF,-- 默认值
	displayName = "颜色",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-vec3"></a>
## Mini.Vec3

- 参数及类型：
  - vec3:[**`table`**](../apis/global.md#lua原生数据类型)三维坐标xyz
- 属性配置举例：

```lua
{
	type = Mini.Vec3,-- 类型
	default = Mini.Vec3(0, 0, 0),-- 默认值
	displayName = "位置",
	-- displayNames = {"yaw", "pitch", "roll"},-- 单个字段别名，不填写默认为X,Y,Z
	sort = 1,
	-- format = "%.2f",-- %.0f 整数, %.1f 一位小数
	-- minValue = -10000,-- 最小值, 也可配置 {-10000, -20000, -30000}
	-- maxValue = 10000,-- 最大值, 也可配置 {10000, 20000, 30000}
	-- tips = "属性作用提示",
},
```

<a id="mini-mobtype"></a>
## Mini.MobType

- 参数及类型：
  - mobtype: number,string 官方生物类型id或prefab预制id
- 属性配置举例：

```lua
{
	type = Mini.MobType,-- 类型
	default = 3400,-- 默认值
	displayName = "生物类型",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-block"></a>
## Mini.Block

- 参数及类型：
  - block: number,string 官方方块类型id或prefab预制id
- 属性配置举例：

```lua
{
	type = Mini.Block,-- 类型
	default = 100,-- 默认值
	displayName = "方块类型",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-item"></a>
## Mini.Item

- 参数及类型：
  - item: number,string 官方道具类型id或prefab预制id
- 属性配置举例：

```lua
{
	type = Mini.Item,-- 类型
	default = 11668,-- 默认值
	displayName = "道具",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-effect"></a>
## Mini.Effect

- 参数及类型：
  - effect: number 官方特效类型id
- 属性配置举例：

```lua
{
	type = Mini.Effect,-- 类型
	default = 1051,-- 默认值
	displayName = "特效",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-picture"></a>
## Mini.Picture

- 参数及类型：
  - picture:[**`string`**](../apis/global.md#lua原生数据类型)图片id
- 属性配置举例：

```lua
{
	type = Mini.Picture,-- 类型
	default = "0_10001",-- 默认值
	displayName = "图片",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-buff"></a>
## Mini.Buff

- 参数及类型：
  - buff: number string 官方状态类型id或prefab预制id
- 属性配置举例：

```lua
{
	type = Mini.Buff,-- 类型
	default = 6002,-- 默认值
	displayName = "状态",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-sound"></a>
## Mini.Sound

- 参数及类型：
  - sound:number string 官方音效类型id或prefab预制id
- 属性配置举例：

```lua
{
	type = Mini.Sound,-- 类型
	default = 10713,-- 默认值
	displayName = "boss出场音效",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```

<a id="mini-model"></a>
## Mini.Model

- 参数及类型：
  - model:[**`string`**](../apis/global.md#lua原生数据类型)模型id
- 属性配置举例：

```lua
{
	type = Mini.Model,-- 类型
	default = "mob_3510",-- 默认值
	displayName = "模型",-- 属性别名
	sort = 1,
	-- tips = "属性作用提示",
},
```
