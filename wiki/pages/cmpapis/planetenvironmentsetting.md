> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/planetenvironmentsetting.html>（抓取于 2026-11-04）

# 星球环境组件接口 `PlanetEnvironmentSetting`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetSkybox(...)](#setskybox) | 设置天空盒模板 |
| 2 | [SetSkyBoxMap(...)](#setskyboxmap) | 设置天空盒贴图 |
| 3 | [SetSkyBoxColor(...)](#setskyboxcolor) | 设置天空盒颜色 |
| 4 | [SetSkyBoxAttr(...)](#setskyboxattr) | 设置天空盒属性 |
| 5 | [SetSkyBoxAttrWithNoTime(...)](#setskyboxattrwithnotime) | 设置天空盒属性(不带时间) |
| 6 | [SetSkyBoxSwitch(...)](#setskyboxswitch) | 设置天空盒开关 |

## SetSkybox

- 参数及类型：
  - value:**`Mini.SkyBox`** 天空盒模板索引或环境资源ID，默认0。
  - forceRefresh:未声明
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数是number或string并写入属性后返回true，非当前星球或无World也为true；其他类型返回false。true不表示模板有效、资源加载成功或渲染完成。
- 该方法的其他说明：保存天空盒模板；仅当当前主玩家位于本星球且World存在时更新全局环境并请求刷新。模板读取、资源加载和最终显示不作为返回成功条件。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, forceRefresh
local component = self:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkybox(value, forceRefresh)
end
```

## SetSkyBoxMap

- 参数及类型：
  - itype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 贴图类型：1天空、2太阳、3月亮。
  - value:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 图片资源编码（类型_ID等），兼容数值图片ID。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 贴图类型通过范围校验且图片为string或number，保存后返回true；校验失败返回false。非当前星球、接口缺失、空字符串或资源解析/加载失败仍可能为true。
- 该方法的其他说明：按贴图类型保存星球天空盒覆盖图片，当前星球存在环境接口时立即请求应用；同一类型覆盖旧配置，返回值不验证图片解析或加载结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：itype, value
local component = self:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxMap(itype, value)
end
```

## SetSkyBoxColor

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
local component = self:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxColor(timeNode, itype, value)
end
```

## SetSkyBoxAttr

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
local component = self:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxAttr(timeNode, itype, value)
end
```

## SetSkyBoxAttrWithNoTime

- 参数及类型：
  - itype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 1整体金属度、2整体粗糙度（SkyboxAttrNoTime）。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质强度标量，可传数值或数值字符串。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 类型/范围校验与数值转换通过并保存后返回true，失败返回false；非当前星球或环境接口缺失时仍返回true，不确认全局材质已更新。
- 该方法的其他说明：保存不随时间节点变化的整体金属度或粗糙度覆盖；同一属性覆盖旧值，当前星球且环境接口存在时请求应用到全局材质参数，可能开启自定义天空。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：itype, value
local component = self:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxAttrWithNoTime(itype, value)
end
```

## SetSkyBoxSwitch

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
local component = self:GetComponent("PlanetEnvironmentSetting")
if component then
    local result = component:SetSkyBoxSwitch(timeNode, itype, value)
end
```
