> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/move.html>（抓取于 2026-11-04）

# 移动组件接口 `Move`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [Jump(...)](#jump) | 跳跃 |
| 2 | [AppendSpeed(...)](#appendspeed) | 给对象附加一个速度 |
| 3 | [TryActorMoveToActor(...)](#tryactormovetoactor) | 移动到目标对象处 |
| 4 | [TryActorMoveToPos(...)](#tryactormovetopos) | 移动到目标位置 |
| 5 | [SetFaceDir(...)](#setfacedir) | 设置对象朝向 |
| 6 | [GetFaceDir(...)](#getfacedir) | 获取对象朝向 |
| 7 | [SetFaceYaw(...)](#setfaceyaw) | 设置对象视角偏移角度 |
| 8 | [GetFaceYaw(...)](#getfaceyaw) | 获取对象视角偏移角度 |
| 9 | [TurntoPos(...)](#turntopos) | 转向目标位置 |
| 10 | [TurnToAcor(...)](#turntoacor) | 转向目标对象 |
| 11 | [TurnFaceYaw(...)](#turnfaceyaw) | 转动对象横向偏移角度 |

## Jump

- 参数及类型：无
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：向当前actor请求一次跳跃并调用跳跃同步；需要actor存在，实际起跳仍受移动实现与角色状态限制，不返回执行结果。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Move")
if component then
    component:Jump()
end
```

## AppendSpeed

- 参数及类型：
  - vx:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界X方向附加运动量，旧制单位格/逻辑tick。
  - vy:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界Y方向附加运动量，旧制格/逻辑tick，正值向上。
  - vz:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界Z方向附加运动量，旧制单位格/逻辑tick。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：给当前actor叠加旧移动制的运动冲量；各分量乘100后传入setMotionChange，新移动实现再做兼容换算。数值类型错误或无actor时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：vx, vy, vz
local component = self:GetComponent("Move")
if component then
    component:AppendSpeed(vx, vy, vz)
end
```

## TryActorMoveToActor

- 参数及类型：
  - target:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标对象数值标识，实际解释待确认。
  - speed:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 移动速度，单位和有效范围待确认。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：将目标对象ID和速度原样交给actor.tryActorMoveToActor；需要number参数和actor。本次检出代码未找到该底层方法的定义/导出，实际可调用性和移动行为待确认，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：target, speed
local component = self:GetComponent("Move")
if component then
    component:TryActorMoveToActor(target, speed)
end
```

## TryActorMoveToPos

- 参数及类型：
  - x:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标世界X坐标，单位格。
  - y:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标世界Y坐标，单位格。
  - z:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标世界Z坐标，单位格。
  - speed:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 移动速度，单位和有效范围待确认。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：将目标坐标乘100并把速度原样交给actor.tryActorMoveToPos；需要number参数和actor。本次检出代码未找到该底层方法的定义/导出，实际可调用性与移动行为待确认，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z, speed
local component = self:GetComponent("Move")
if component then
    component:TryActorMoveToPos(x, y, z, speed)
end
```

## SetFaceDir

- 参数及类型：
  - vx:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界朝向向量X分量，无量纲。
  - vy:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界朝向向量Y分量，无量纲，控制俯仰。
  - vz:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界朝向向量Z分量；三分量应组成非零方向。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：按世界方向向量设置actor的朝向yaw和pitch；底层将向量转换为角度，需要actor及其移动组件。参数类型错误或无actor时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：vx, vy, vz
local component = self:GetComponent("Move")
if component then
    component:SetFaceDir(vx, vy, vz)
end
```

## GetFaceDir

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 有actor时返回X、Y、Z三个方向分量；actor无移动组件时为0、0、0；没有actor时返回nil（无返回值）。元数据仅声明Mini.Number，完整三返回值见函数注释。
- 该方法的其他说明：读取actor当前yaw和pitch对应的世界朝向向量，以X、Y、Z三个number返回；现有元数据只保留一个Mini.Number类型槽。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Move")
if component then
    local result = component:GetFaceDir()
end
```

## SetFaceYaw

- 参数及类型：
  - yaw:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 绝对水平朝向角，单位度。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置actor的水平朝向角yaw，并交由底层更新朝向表现；需要actor及移动组件。本层不归一化或截断角度，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：yaw
local component = self:GetComponent("Move")
if component then
    component:SetFaceYaw(yaw)
end
```

## GetFaceYaw

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回yaw角（度）；actor存在但没有移动组件时返回0；没有actor时返回nil。
- 该方法的其他说明：读取actor移动组件保存的绝对水平朝向yaw，单位度；不进行角度归一化。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Move")
if component then
    local result = component:GetFaceYaw()
end
```

## TurntoPos

- 参数及类型：
  - arg1:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标X坐标；方法缺失，单位待确认。
  - arg2:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标Y坐标；方法缺失，单位待确认。
  - arg3:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标Z坐标；方法缺失，单位待确认。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：历史开放声明意图为转向世界坐标；本次检出Move及Component基类未找到同名方法定义，实际调用不可确认，需先确认实现，不能保证生效。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：arg1, arg2, arg3
local component = self:GetComponent("Move")
if component then
    component:TurntoPos(arg1, arg2, arg3)
end
```

## TurnToAcor

- 参数及类型：
  - arg1:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标对象ID；方法缺失，标识解释待确认。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：历史开放声明意图为转向目标对象；本次检出Move及Component基类未找到同名方法定义，实际调用不可确认，需先确认实现，不能保证生效。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：arg1
local component = self:GetComponent("Move")
if component then
    component:TurnToAcor(arg1)
end
```

## TurnFaceYaw

- 参数及类型：
  - offset:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 水平朝向增量，单位度，可正可负。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：读取当前yaw后叠加指定角度，调用底层设置水平朝向；需要actor及移动组件才能生效。本层不归一化角度，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：offset
local component = self:GetComponent("Move")
if component then
    component:TurnFaceYaw(offset)
end
```
