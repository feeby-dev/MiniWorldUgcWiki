> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/effect.html>（抓取于 2026-11-04）

# 特效组件接口 `Effect`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [PlayParticle(...)](#playparticle) | 设置特效并播放 |
| 2 | [SetIsLoop(...)](#setisloop) | 设置粒子循环 |
| 3 | [PlayBodyEffectById(...)](#playbodyeffectbyid) | 播放身体特效 |
| 4 | [StopBodyEffectById(...)](#stopbodyeffectbyid) | 停止身体特效 |
| 5 | [PlayEffectParticleForUin(...)](#playeffectparticleforuin) | 为指定玩家播放粒子特效 |
| 6 | [StopEffectParticleForUin(...)](#stopeffectparticleforuin) | 请求停止指定玩家粒子特效 |
| 7 | [SetParticleId(...)](#setparticleid) | 设置粒子特效资源 |

## PlayParticle

- 参数及类型：
  - value:[**`Mini.Effect`**](../introduction/componentattr.md#mini-effect) 特效ID或路径；none、0、-1002或空串停止。
  - force:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 是否强制重播，默认false。
  - offsetY:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Y轴偏移（格），必填。
  - bLoop:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 是否循环播放，默认false。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置对象的粒子特效资源及循环状态并请求播放；资源相同且force不为true时直接跳过，包括循环状态更新。缺少底层组件时不处理，无返回值，最终显示取决于资源和客户端条件。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, force, offsetY, bLoop
local component = self:GetComponent("Effect")
if component then
    component:PlayParticle(value, force, offsetY, bLoop)
end
```

## SetIsLoop

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 是否循环播放，true循环、false不循环。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。
- 该方法的其他说明：修改对象粒子循环标志；标志改变且已有资源时，底层会强制重新播放该资源，偏移使用底层默认0。 参数非boolean或底层组件缺失时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("Effect")
if component then
    component:SetIsLoop(value)
end
```

## PlayBodyEffectById

- 参数及类型：
  - value:[**`Mini.Effect`**](../introduction/componentattr.md#mini-effect) 特效ID或名称。
  - scale:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 缩放倍率，默认1。
  - ptime:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 时长（秒），默认-1。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 找到特效名称且底层组件存在、已调用播放接口时为true；资源类型错误、数字ID无定义或组件缺失时为false。
- 该方法的其他说明：请求在对象身上播放指定特效，并走底层的追踪玩家广播路径；最终加载与显示不由返回值确认。 播放分支取决于对象类别及模型是否就绪。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, scale, ptime
local component = self:GetComponent("Effect")
if component then
    local result = component:PlayBodyEffectById(value, scale, ptime)
end
```

## StopBodyEffectById

- 参数及类型：
  - value:[**`Mini.Effect`**](../introduction/componentattr.md#mini-effect) 特效ID或名称。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 找到特效名称且底层组件存在、已调用停止接口时为true；资源类型错误、数字ID无定义或组件缺失时为false。
- 该方法的其他说明：请求停止对象身上的指定特效，并走底层追踪玩家广播路径；不确认原先存在该特效或已完成停止。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("Effect")
if component then
    local result = component:StopBodyEffectById(value)
end
```

## PlayEffectParticleForUin

- 参数及类型：
  - uin:**`Mini.Player`** 目标玩家uin。
  - particleId:[**`Mini.Effect`**](../introduction/componentattr.md#mini-effect) 特效ID或路径；0或空串不处理。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 底层组件存在且particleId为number或string时为true；组件缺失或类型不符时为false。
- 该方法的其他说明：请求为指定玩家播放此对象的粒子特效；本机目标直接设置，非本机目标仅主机且网络可用时发送定向消息。 返回true仅表示Lua已调用底层，不保证消息发送或资源显示。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：uin, particleId
local component = self:GetComponent("Effect")
if component then
    local result = component:PlayEffectParticleForUin(uin, particleId)
end
```

## StopEffectParticleForUin

- 参数及类型：
  - uin:**`Mini.Player`** 目标玩家uin。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 始终为true，包括底层组件缺失或底层忽略空资源请求的情况。
- 该方法的其他说明：以空资源参数调用指定玩家粒子接口；当前底层SetParticleIdForUin会对数字0和空字符串直接返回，因此本调用不实际停止特效。 不能将返回true解释为已停止或消息已发送。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：uin
local component = self:GetComponent("Effect")
if component then
    local result = component:StopEffectParticleForUin(uin)
end
```

## SetParticleId

- 参数及类型：
  - value:[**`Mini.Effect`**](../introduction/componentattr.md#mini-effect) 特效ID或路径；none、0、-1002或空串停止。
  - force:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 是否强制重播，默认false。
  - offsetY:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Y轴偏移（底层单位），默认0。
  - bLoop:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 是否循环播放，默认false。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。
- 该方法的其他说明：设置对象粒子资源、Y偏移和循环标志。 相同资源且force不为true时直接跳过，连循环标志也不更新；组件缺失或资源类型错误时不处理，无返回值。 底层请求播放并标记属性待同步；资源加载、客户端可见条件决定最终表现，不提供成功确认。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, force, offsetY, bLoop
local component = self:GetComponent("Effect")
if component then
    component:SetParticleId(value, force, offsetY, bLoop)
end
```
