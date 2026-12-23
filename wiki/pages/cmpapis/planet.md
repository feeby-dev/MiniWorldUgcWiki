> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/planet.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="星球组件接口"></a>
# 星球组件接口

本页介绍星球中玩家脚本可访问的组件函数和属性。

示例中的 `virObj` 为已取得的游戏对象，组件须已挂载；`GetComponent` 不会自动添加组件。 公开函数调用和属性写入要求组件有效且启用。属性默认值、范围为配置声明，实际读写以组件行为为准。

| 组件 | 标识 | 专用函数数 | 公开属性数 |
|---|---|---|---|
| [星球基础环境组件](#component-planetbaseenvsetting) | `PlanetBaseEnvSetting` | 4 | 9 |
| [星球环境组件](#component-planetenvironmentsetting) | `PlanetEnvironmentSetting` | 6 | 9 |
| [星球规则组件](#component-planetrule) | `PlanetRule` | 2 | 1 |
| [星球声音组件](#component-planetsoundsetting) | `PlanetSoundSetting` | 2 | 1 |

<a id="component-common"></a>
## 通用组件接口

以下成员由组件代理统一提供，也适用于没有专用函数的组件。

| 成员 | 说明 |
|---|---|
| `GetName()` | 返回组件标识。 |
| `GetGameObjectId()` | 返回组件所属对象的ID。 |
| `IsValid()` | 返回组件是否有效。 |
| `IsEnable()` | 返回组件是否启用。 |
| `IsEventEnable(fn)` | 查询指定回调是否允许执行；未提供回调时返回nil。 |
| `IsEnableByPos(x, y, z)` | 读取方块坐标处该组件的启用数据；不支持方块数据时返回false。 |
| `SetEnableByPos(x, y, z, flag)` | 写入方块坐标处该组件的启用数据；无返回值。 |
| `__IsDevComponent()` | 返回是否为开发者组件。 |
| `transform` | 只读的变换组件引用，未提供时为nil。 |

<a id="component-planetbaseenvsetting"></a>
## 星球基础环境组件接口 `PlanetBaseEnvSetting`

为星球添加基础环境规则，可配置温度,氧气、天气等基础设置。

<a id="组件枚举"></a>
### 组件枚举

<a id="planetbaseenvsetting-enum-planetbaseenvsetting-weathertype"></a>
#### `PlanetBaseEnvSetting.WeatherType`

| 枚举项 | 显示名称 |
|---|---|
| `PlanetBaseEnvSetting.WeatherType.ShineAndRain` | 随机天气 |
| `PlanetBaseEnvSetting.WeatherType.Shine` | 晴天 |
| `PlanetBaseEnvSetting.WeatherType.Rain` | 雨天 |
| `PlanetBaseEnvSetting.WeatherType.Thunder` | 雷暴 |
| `PlanetBaseEnvSetting.WeatherType.Bad` | 恶劣天气 |
| `PlanetBaseEnvSetting.WeatherType.Snow` | 雪天 |
| `PlanetBaseEnvSetting.WeatherType.Sandduststorm` | 沙尘暴 |
| `PlanetBaseEnvSetting.WeatherType.Tempest` | 暴风雨 |
| `PlanetBaseEnvSetting.WeatherType.Blizzard` | 暴风雪 |
| `PlanetBaseEnvSetting.WeatherType.MeteorShower` | 流星雨 |
| `PlanetBaseEnvSetting.WeatherType.Aurora` | 极光天 |
| `PlanetBaseEnvSetting.WeatherType.VoidFog` | 虚空浓雾 |

<a id="planetbaseenvsetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `weather` | [**`PlanetBaseEnvSetting.WeatherType`**](#planetbaseenvsetting-enum-planetbaseenvsetting-weathertype) | 读写 | `PlanetBaseEnvSetting.WeatherType.ShineAndRain` | 天气；星球全局天气规则，0随机、1晴天至11虚空浓雾，见WeatherType。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需SetGroupWeather(0, 值)或重新应用。 |
| `gravity` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0.6` | 重力；星球重力倍率，无量纲，默认0.6；面板范围0.1～10。启动或切运行模式时应用；直接写属性不更新World，SetGravity不按面板范围截断且底层拒绝负值。；配置范围：0.1～10 |
| `tempSystem` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 温度；是否启用所属World的温度系统，默认true。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需重新应用或调用组件SetTemperature。 |
| `waterPressure` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 水压；是否启用所属World的水压效果，默认true。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需重新应用或调用组件SetWaterPressureEnabled。 |
| `waterPressureCoefficient` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `-1` | 水压系数；水压系数，默认-1；底层仅接受大于0的整数，非正值不覆盖World已有系数。面板范围-1～999999，直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |
| `oxygen` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 氧气；是否启用所属World的氧气效果，默认true。启动或切运行模式且主玩家在本星球时应用；直接写属性仅保存，需重新应用或调用组件SetOxygen。 |
| `oxygenConsumeScale` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `-1` | 氧气消耗倍率；氧气消耗倍率，无量纲，默认-1；底层忽略负值并保留World已有倍率，0表示零消耗倍率。直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |
| `oxygenDamageScale` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `-1` | 氧气伤害倍率；氧气伤害倍率，无量纲，默认-1；底层忽略负值并保留World已有倍率，0表示零伤害倍率。直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |
| `oxygenSafeAreaRadius` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `-1` | 氧气安全区半径；氧气安全区半径（格），默认-1；底层整数接口忽略负值，保留World已有半径。直接写属性仅保存，需重新应用或调用组件设置方法。；配置范围：-1～999999 |

属性访问示例：

```lua
local component = virObj:GetComponent("PlanetBaseEnvSetting")
if component then
    local currentValue = component.weather
    -- value 为按属性类型准备的新值
    component.weather = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetGravity(...)](#planetbaseenvsetting-setgravity) | 设置重力 |
| 2 | [GetGravity(...)](#planetbaseenvsetting-getgravity) | 获取重力 |
| 3 | [SetGroupWeather(...)](#planetbaseenvsetting-setgroupweather) | 设置天气组天气 |
| 4 | [GetGroupWeather(...)](#planetbaseenvsetting-getgroupweather) | 获取天气组天气 |

<a id="planetbaseenvsetting-setgravity"></a>
### SetGravity

- 参数及类型：
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 重力倍率，必填；有效值大于等于0。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) number参数且存在World.SetGravityFactor时返回true，仅表示已调用底层；参数类型错误或依赖缺失返回false。World缺失时数值仍已保存，负值被底层拒绝时也可能返回true。
- 该方法的其他说明：保存星球重力倍率并调用所属World的重力设置；不会把脚本输入截断到编辑器0.1至10范围。底层拒绝负值，但本方法仍可能保存负值并返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:SetGravity(value)
end
```

<a id="planetbaseenvsetting-getgravity"></a>
### GetGravity

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回组件gravity数值，默认0.6；可能与World最终采用的重力不同，例如之前写入被底层拒绝或覆盖受来源优先级限制。
- 该方法的其他说明：读取组件保存的重力倍率，不向World查询当前实际重力。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:GetGravity()
end
```

<a id="planetbaseenvsetting-setgroupweather"></a>
### SetGroupWeather

- 参数及类型：
  - groupid:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 天气组ID，见WeatherGroup（0～9）。
  - weatherid:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 天气ID，见WeatherType（0～11），0为随机天气。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数为number、天气非负且存在所需World接口时返回true；参数无效或无World返回false。true不确认天气组存在或切换结果；0组无World时也已保存weather属性。
- 该方法的其他说明：设置星球全局天气规则或指定地形组天气；0组仅更新全局规则与组件属性，其他组调用World天气管理器，不把一次调用视作天气已经切换成功。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：groupid, weatherid
local component = virObj:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:SetGroupWeather(groupid, weatherid)
end
```

<a id="planetbaseenvsetting-getgroupweather"></a>
### GetGroupWeather

- 参数及类型：
  - groupid:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 天气组ID，见WeatherGroup（0～9）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 0组返回组件weather（默认0随机）；其他组返回World查询结果，缺少环境或指定组不存在时底层回退1晴天；参数非number或非0组无World时返回nil。
- 该方法的其他说明：查询天气组：0组返回组件保存的全局天气规则，其他组向所属World读取当前组天气；这两条路径的值分别表示规则与当前天气。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：groupid
local component = virObj:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:GetGroupWeather(groupid)
end
```

<a id="component-planetenvironmentsetting"></a>
## 星球环境组件接口 `PlanetEnvironmentSetting`

为星球添加环境配置，可配置时间流逝速度、天空盒模板等。

<a id="planetenvironmentsetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `skybox` | **`Mini.SkyBox`** | 读写 | `0` | 环境 |
| `filter` | **`Mini.SkyBoxFilter`** | 读写 | `0` | 滤镜 |
| `lockEnvTime` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 固定星球环境；是否锁定本星球的环境时间，默认false；启用时使用envTime。直接写属性不刷新全局环境，需重新应用或调用组件SetLockEnvTime。 |
| `envTime` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `16` | 固定环境时间；锁定环境时间（小时），默认16，面板范围0～23，仅lockEnvTime为true时用于锁定。直接写属性仅保存；组件SetEnvTime向下取整并请求应用，未按面板范围截断。；配置范围：0～23 |
| `skyboxMaps` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` |   |
| `skyboxColors` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` |   |
| `skyboxAttrs` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` |   |
| `skyboxAttrsNoTime` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` |   |
| `skyboxSwitches` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` |   |

属性访问示例：

```lua
local component = virObj:GetComponent("PlanetEnvironmentSetting")
if component then
    local currentValue = component.skybox
    -- value 为按属性类型准备的新值
    component.skybox = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetSkybox(...)](#planetenvironmentsetting-setskybox) | 设置天空盒模板 |
| 2 | [SetSkyBoxMap(...)](#planetenvironmentsetting-setskyboxmap) | 设置天空盒贴图 |
| 3 | [SetSkyBoxColor(...)](#planetenvironmentsetting-setskyboxcolor) | 设置天空盒颜色 |
| 4 | [SetSkyBoxAttr(...)](#planetenvironmentsetting-setskyboxattr) | 设置天空盒属性 |
| 5 | [SetSkyBoxAttrWithNoTime(...)](#planetenvironmentsetting-setskyboxattrwithnotime) | 设置天空盒属性(不带时间) |
| 6 | [SetSkyBoxSwitch(...)](#planetenvironmentsetting-setskyboxswitch) | 设置天空盒开关 |

<a id="planetenvironmentsetting-setskybox"></a>
### SetSkybox

- 参数及类型：
  - value:**`Mini.SkyBox`** 天空盒模板索引或环境资源ID，必填。
  - forceRefresh:**`boolean&#124;nil`** 内部或直接脚本调用可选；true强制刷新同模板，省略时仅模板变化才刷新，触发器不提供此槽。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数是number或string并写入属性后返回true，非当前星球或无World也为true；其他类型返回false。true不表示模板有效、资源加载成功或渲染完成。
- 该方法的其他说明：保存天空盒模板；仅当当前主玩家位于本星球且World存在时更新全局环境并请求刷新。模板读取、资源加载和最终显示不作为返回成功条件。现有元数据只声明模板参数，但天空盒类型尚无积木映射，可直接脚本调用；可选forceRefresh=true强制刷新相同模板。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, forceRefresh
local component = virObj:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkybox(value, forceRefresh)
end
```

<a id="planetenvironmentsetting-setskyboxmap"></a>
### SetSkyBoxMap

- 参数及类型：
  - itype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 贴图类型：1天空、2太阳、3月亮。
  - value:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 图片资源编码（类型_ID等），兼容数值图片ID。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 贴图类型通过范围校验且图片为string或number，保存后返回true；校验失败返回false。非当前星球、接口缺失、空字符串或资源解析/加载失败仍可能为true。
- 该方法的其他说明：按贴图类型保存星球天空盒覆盖图片，当前星球存在环境接口时立即请求应用；同一类型覆盖旧配置，返回值不验证图片解析或加载结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：itype, value
local component = virObj:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxMap(itype, value)
end
```

<a id="planetenvironmentsetting-setskyboxcolor"></a>
### SetSkyBoxColor

- 参数及类型：
  - timeNode:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 小时节点0/4/6/8/12/16/18/20/24，>24为全部。
  - itype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 颜色类型，见SkyboxColor（1～12）。
  - value:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) Mini.Color，RGB通常0～255、a默认255；兼容0xRRGGBB。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数通过校验并保存覆盖配置返回true；校验不通过返回false。非当前星球、环境接口缺失或时间节点无效仍可能返回true，不代表已显示。 颜色无法解析时返回false；传入不可索引的错误类型可能抛Lua错误，不能当作false分支。
- 该方法的其他说明：按时间节点与颜色类型保存天空盒颜色覆盖配置；当前星球才尝试应用，并可能开启自定义天空。颜色alpha仅保存在配置中，当前应用链只使用RGB。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：timeNode, itype, value
local component = virObj:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxColor(timeNode, itype, value)
end
```

<a id="planetenvironmentsetting-setskyboxattr"></a>
### SetSkyBoxAttr

- 参数及类型：
  - timeNode:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 小时节点0/4/6/8/12/16/18/20/24，>24为全部。
  - itype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 属性类型，见SkyboxAttr（1～14）；9模板仅保存。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 属性值；10水透明度0透明/100不透明，11水镜面度用百分值。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数通过校验并保存覆盖配置返回true；校验不通过返回false。非当前星球、环境接口缺失或时间节点无效仍可能返回true，不代表已显示。 属性9虽被保存但下游无执行分支。
- 该方法的其他说明：按时间节点和属性类型保存天空盒数值覆盖，当前星球才尝试应用；可能开启自定义天空。属性9模板虽通过校验，但当前下游没有执行分支，不能依此切换模板。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：timeNode, itype, value
local component = virObj:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxAttr(timeNode, itype, value)
end
```

<a id="planetenvironmentsetting-setskyboxattrwithnotime"></a>
### SetSkyBoxAttrWithNoTime

- 参数及类型：
  - itype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 1整体金属度、2整体粗糙度（SkyboxAttrNoTime）。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质强度标量，可传数值或数值字符串。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 类型/范围校验与数值转换通过并保存后返回true，失败返回false；非当前星球或环境接口缺失时仍返回true，不确认全局材质已更新。
- 该方法的其他说明：保存不随时间节点变化的整体金属度或粗糙度覆盖；同一属性覆盖旧值，当前星球且环境接口存在时请求应用到全局材质参数，可能开启自定义天空。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：itype, value
local component = virObj:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxAttrWithNoTime(itype, value)
end
```

<a id="planetenvironmentsetting-setskyboxswitch"></a>
### SetSkyBoxSwitch

- 参数及类型：
  - timeNode:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 小时节点0/4/6/8/12/16/18/20/24，>24为全部。
  - itype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 雾开关类型，SkyboxSwitch.Fogenable（1）。
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true开雾，false关雾。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数通过校验并保存覆盖配置返回true；校验不通过返回false。非当前星球、环境接口缺失或时间节点无效仍可能返回true，不代表已显示。
- 该方法的其他说明：按时间节点保存星球天空盒雾开关覆盖；当前星球才尝试应用，可能开启自定义天空；不改变其他天空盒开关。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：timeNode, itype, value
local component = virObj:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxSwitch(timeNode, itype, value)
end
```

<a id="component-planetrule"></a>
## 星球规则组件接口 `PlanetRule`

为星球添加规则，

<a id="planetrule-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `voidNightEnabled` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 虚空之夜；星球是否允许虚空之夜，默认true；这是后续天气逻辑读取的许可，不表示当前天气。启动或切运行模式时写入World，直接写属性仅保存，需SetVoidNightEnabled或重新应用。 |

属性访问示例：

```lua
local component = virObj:GetComponent("PlanetRule")
if component then
    local currentValue = component.voidNightEnabled
    -- value 为按属性类型准备的新值
    component.voidNightEnabled = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetVoidNightEnabled(...)](#planetrule-setvoidnightenabled) | 设置虚空之夜 |
| 2 | [GetVoidNightEnabled(...)](#planetrule-getvoidnightenabled) | 获取虚空之夜 |

<a id="planetrule-setvoidnightenabled"></a>
### SetVoidNightEnabled

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许虚空之夜，false禁止；必填。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) boolean参数且存在World时调用设置并返回true；类型错误或无World时返回nil，无World但类型有效时仍会保存组件开关。
- 该方法的其他说明：保存星球虚空之夜许可开关并写入所属World规则；不会立即开启或结束一次虚空之夜，后续天气逻辑读取该许可。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("PlanetRule")
if component then
    local result = component:SetVoidNightEnabled(value)
end
```

<a id="planetrule-getvoidnightenabled"></a>
### GetVoidNightEnabled

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 属性恰为false时返回false，其他值（含nil）返回true；组件默认true。
- 该方法的其他说明：读取组件保存的虚空之夜许可开关；不查询当前是否正处于虚空之夜，也不读取World实际天气。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("PlanetRule")
if component then
    local result = component:GetVoidNightEnabled()
end
```

<a id="component-planetsoundsetting"></a>
## 星球声音组件接口 `PlanetSoundSetting`

为星球添加声音配置，可配置背景音乐等。

<a id="planetsoundsetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `music` | [**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) | 读写 | `35443` | 背景音乐；星球背景音乐标识，默认35443。启动或切运行模式且主玩家在本星球时请求播放；直接写属性仅保存，需SetBackgroundMusic或重新应用。0、-1002、空串回退地图默认音乐。 |

属性访问示例：

```lua
local component = virObj:GetComponent("PlanetSoundSetting")
if component then
    local currentValue = component.music
    -- value 为按属性类型准备的新值
    component.music = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetBackgroundMusic(...)](#planetsoundsetting-setbackgroundmusic) | 设置背景音乐 |
| 2 | [GetBackgroundMusic(...)](#planetsoundsetting-getbackgroundmusic) | 获取背景音乐 |

<a id="planetsoundsetting-setbackgroundmusic"></a>
### SetBackgroundMusic

- 参数及类型：
  - value:[**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) 声音ID；nil、0、-1002、空串及其他类型按地图音乐规则回退。
- 返回值及类型：未声明。
- 该方法的其他说明：有所属World时保存音乐并为当前主玩家请求循环播放（音量100、音调1.0）；先停止本机音乐管理器的当前音乐。直接调用不检查主玩家是否在本星球，返回值不反馈播放结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("PlanetSoundSetting")
if component then
    component:SetBackgroundMusic(value)
end
```

<a id="planetsoundsetting-getbackgroundmusic"></a>
### GetBackgroundMusic

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) 返回保存的music值，默认数值35443；无World的设置调用不会更新它，直接脚本写入其他类型也会原样返回。该值不能证明已成功播放。
- 该方法的其他说明：返回组件保存的背景音乐标识，不查询当前主玩家实际正在播放的音乐。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("PlanetSoundSetting")
if component then
    local result = component:GetBackgroundMusic()
end
```
