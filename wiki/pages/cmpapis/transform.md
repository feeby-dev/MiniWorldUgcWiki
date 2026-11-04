> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/transform.html>（抓取于 2026-11-04）

# 变换组件接口 `Transform`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetPosition(...)](#setposition) | 设置局部坐标 |
| 2 | [GetPosition(...)](#getposition) | 获取局部坐标 |
| 3 | [GetWorldPosition(...)](#getworldposition) | 获取世界坐标 |
| 4 | [SetWorldPosition(...)](#setworldposition) | 设置世界坐标 |
| 5 | [GetScale(...)](#getscale) | 获取局部缩放 |
| 6 | [SetScale(...)](#setscale) | 设置局部缩放 |
| 7 | [GetWorldScale(...)](#getworldscale) | 获取世界缩放 |
| 8 | [SetWorldScale(...)](#setworldscale) | 设置世界缩放 |
| 9 | [GetRotationEuler(...)](#getrotationeuler) | 获取局部旋转 |
| 10 | [SetRotationEuler(...)](#setrotationeuler) | 设置局部旋转 |
| 11 | [GetWorldRotationEuler(...)](#getworldrotationeuler) | 获取世界旋转 |
| 12 | [SetWorldRotationEuler(...)](#setworldrotationeuler) | 设置世界旋转 |
| 13 | [GetRotation(...)](#getrotation) | GetRotation |
| 14 | [SetRotation(...)](#setrotation) | 设置局部旋转四元数 |
| 15 | [GetWorldRotation(...)](#getworldrotation) | GetWorldRotation |
| 16 | [SetWorldRotation(...)](#setworldrotation) | 设置世界旋转四元数 |

## SetPosition

- 参数及类型：
  - x:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 相对父节点的局部坐标，含数值x、y、z，1格对应底层100单位；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，未限制数值范围。
  - y:未声明
  - z:未声明
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置对象Actor相对父节点的局部坐标，单位为格；实体对象写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = self:GetComponent("Transform")
if component then
    component:SetPosition(x, y, z)
end
```

## GetPosition

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 返回含x、y、z的Mini.Vec3，表示相对父节点的局部坐标，单位为格；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor相对父节点的局部坐标，将底层坐标除以100换算为格。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    local result = component:GetPosition()
end
```

## GetWorldPosition

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 返回含x、y、z的Mini.Vec3，表示世界坐标，单位为格；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor的世界坐标，将底层坐标除以100换算为格。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    local result = component:GetWorldPosition()
end
```

## SetWorldPosition

- 参数及类型：
  - x:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 世界坐标，含数值x、y、z，1格对应底层100单位；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，未限制数值范围。
  - y:未声明
  - z:未声明
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置对象Actor的世界坐标，单位为格；实体对象写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = self:GetComponent("Transform")
if component then
    component:SetWorldPosition(x, y, z)
end
```

## GetScale

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Scale`** 返回含x、y、z的Mini.Vec3，表示相对父节点的局部缩放，1为原尺寸、无单位；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor相对父节点的局部三轴缩放倍率。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    local result = component:GetScale()
end
```

## SetScale

- 参数及类型：
  - x:**`Mini.Scale`** 相对父节点的局部三轴倍率，1表示原尺寸，无单位；脚本支持含数值x、y、z的table或x、y、z三个数值，单个userdata不会按向量处理。各轴最小0.01，无代码上限；属性面板0.1至999不是本接口限制。无默认值。
  - y:未声明
  - z:未声明
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置对象Actor相对父节点的局部缩放，各轴小于或等于0.01时截断为0.01；更新自动平铺，并对实体请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = self:GetComponent("Transform")
if component then
    component:SetScale(x, y, z)
end
```

## GetWorldScale

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Scale`** 返回含x、y、z的Mini.Vec3，表示世界缩放，1为原尺寸、无单位；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor的世界三轴缩放倍率。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    local result = component:GetWorldScale()
end
```

## SetWorldScale

- 参数及类型：
  - x:**`Mini.Scale`** 世界三轴倍率，1表示原尺寸，无单位；脚本支持含数值x、y、z的table或x、y、z三个数值，单个userdata不会按向量处理。各轴最小0.01，无代码上限；属性面板0.1至999不是本接口限制。无默认值。
  - y:未声明
  - z:未声明
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置对象Actor的世界缩放，各轴小于或等于0.01时截断为0.01；更新自动平铺，并对实体请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = self:GetComponent("Transform")
if component then
    component:SetWorldScale(x, y, z)
end
```

## GetRotationEuler

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Rotation`** 返回含x、y、z的Mini.Vec3，表示相对父节点的局部欧拉角，单位为度；gameObject或Actor不存在时返回nil。欧拉角由底层四元数转换，数值表达不保证与设置时相同。
- 该方法的其他说明：读取对象Actor相对父节点的局部旋转，并转换为欧拉角。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    local result = component:GetRotationEuler()
end
```

## SetRotationEuler

- 参数及类型：
  - x:**`Mini.Rotation`** 相对父节点的局部欧拉角，含数值x、y、z，单位为度；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，Lua不限制角度范围。
  - y:未声明
  - z:未声明
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置对象Actor相对父节点的局部欧拉角，单位为度；实体写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = self:GetComponent("Transform")
if component then
    component:SetRotationEuler(x, y, z)
end
```

## GetWorldRotationEuler

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Rotation`** 返回含x、y、z的Mini.Vec3，表示世界欧拉角，单位为度；gameObject或Actor不存在时返回nil。欧拉角由底层四元数转换，数值表达不保证与设置时相同。
- 该方法的其他说明：读取对象Actor的世界旋转，并转换为欧拉角。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    local result = component:GetWorldRotationEuler()
end
```

## SetWorldRotationEuler

- 参数及类型：
  - x:**`Mini.Rotation`** 世界欧拉角，含数值x、y、z，单位为度；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，Lua不限制角度范围。
  - y:未声明
  - z:未声明
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置对象Actor的世界欧拉角，单位为度；实体写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = self:GetComponent("Transform")
if component then
    component:SetWorldRotationEuler(x, y, z)
end
```

## GetRotation

- 参数及类型：无
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    component:GetRotation()
end
```

## SetRotation

- 参数及类型：
  - x:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数x分量，或含x、y、z、w的Rainbow.Quaternionf；分量无单位，无默认值。
  - y:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数y分量；单userdata调用时省略，四数值调用时必须提供。
  - z:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数z分量；单userdata调用时省略，四数值调用时必须提供。
  - w:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数w分量；单userdata调用时省略，四数值调用时必须提供。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。
- 该方法的其他说明：设置对象Actor相对父节点的局部旋转四元数。 支持一个四元数userdata或四个数值，普通table不作为四元数重载；缺少Actor或分量时不写入。 实体写入后请求ActionGroup或MotionGroup同步，无返回值；Lua不校验归一化或分量范围。 触发器使用 x、y、z、w 四个数值槽；脚本仍可使用原有单 userdata 重载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z, w
local component = self:GetComponent("Transform")
if component then
    component:SetRotation(x, y, z, w)
end
```

## GetWorldRotation

- 参数及类型：无
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Transform")
if component then
    component:GetWorldRotation()
end
```

## SetWorldRotation

- 参数及类型：
  - x:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数x分量，或含x、y、z、w的Rainbow.Quaternionf；分量无单位，无默认值。
  - y:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数y分量；单userdata调用时省略，四数值调用时必须提供。
  - z:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数z分量；单userdata调用时省略，四数值调用时必须提供。
  - w:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数w分量；单userdata调用时省略，四数值调用时必须提供。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。
- 该方法的其他说明：设置对象Actor的世界旋转四元数。 支持一个四元数userdata或四个数值，普通table不作为四元数重载；缺少Actor或分量时不写入。 实体写入后请求ActionGroup或MotionGroup同步，无返回值；Lua不校验归一化或分量范围。 触发器使用 x、y、z、w 四个数值槽；脚本仍可使用原有单 userdata 重载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z, w
local component = self:GetComponent("Transform")
if component then
    component:SetWorldRotation(x, y, z, w)
end
```
