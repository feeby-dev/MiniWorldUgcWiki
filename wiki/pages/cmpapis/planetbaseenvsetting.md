> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/planetbaseenvsetting.html>（抓取于 2026-11-04）

# 星球基础环境组件接口 `PlanetBaseEnvSetting`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetGravity(...)](#setgravity) | 设置重力 |
| 2 | [GetGravity(...)](#getgravity) | 获取重力 |
| 3 | [SetGroupWeather(...)](#setgroupweather) | 设置天气组天气 |
| 4 | [GetGroupWeather(...)](#getgroupweather) | 获取天气组天气 |

## SetGravity

- 参数及类型：
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 重力倍率，默认0.6；有效值大于等于0。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) number参数且存在World.SetGravityFactor时返回true，仅表示已调用底层；参数类型错误或依赖缺失返回false。World缺失时数值仍已保存，负值被底层拒绝时也可能返回true。
- 该方法的其他说明：保存星球重力倍率并调用所属World的重力设置；不会把脚本输入截断到编辑器0.1至10范围。底层拒绝负值，但本方法仍可能保存负值并返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:SetGravity(value)
end
```

## GetGravity

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回组件gravity数值，默认0.6；可能与World最终采用的重力不同，例如之前写入被底层拒绝或覆盖受来源优先级限制。
- 该方法的其他说明：读取组件保存的重力倍率，不向World查询当前实际重力。
- 具体使用案例如下：

```lua
local component = self:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:GetGravity()
end
```

## SetGroupWeather

- 参数及类型：
  - groupid:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 天气组ID，见WeatherGroup（0～9）。
  - weatherid:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 天气ID，见WeatherType（0～11），0为随机天气。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数为number、天气非负且存在所需World接口时返回true；参数无效或无World返回false。true不确认天气组存在或切换结果；0组无World时也已保存weather属性。
- 该方法的其他说明：设置星球全局天气规则或指定地形组天气；0组仅更新全局规则与组件属性，其他组调用World天气管理器，不把一次调用视作天气已经切换成功。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：groupid, weatherid
local component = self:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:SetGroupWeather(groupid, weatherid)
end
```

## GetGroupWeather

- 参数及类型：
  - groupid:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 天气组ID，见WeatherGroup（0～9）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 0组返回组件weather（默认0随机）；其他组返回World查询结果，缺少环境或指定组不存在时底层回退1晴天；参数非number或非0组无World时返回nil。
- 该方法的其他说明：查询天气组：0组返回组件保存的全局天气规则，其他组向所属World读取当前组天气；这两条路径的值分别表示规则与当前天气。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：groupid
local component = self:GetComponent("PlanetBaseEnvSetting")
if component then
    local result = component:GetGroupWeather(groupid)
end
```
