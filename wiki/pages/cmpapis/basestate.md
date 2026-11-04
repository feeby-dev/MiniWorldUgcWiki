> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/basestate.html>（抓取于 2026-11-04）

# 基础状态组件接口 `BaseState`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetAbilityGroupState(...)](#setabilitygroupstate) | 设置能力组开关 |
| 2 | [GetAbilityGroupState(...)](#getabilitygroupstate) | 获取能力组开关 |
| 3 | [SetAbilityState(...)](#setabilitystate) | 设置能力开关 |
| 4 | [GetAbilityState(...)](#getabilitystate) | 获取能力开关 |

## SetAbilityGroupState

- 参数及类型：
  - abilityGroupId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力组ID，见EDefaultAbilityGroupID（0～3）。
  - bOpen:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用能力组，false禁用。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：调用底层设置后返回true；没有生物对象或编辑预制体时返回nil。true不验证能力激活或同步结果；现有元数据未声明返回类型。
- 该方法的其他说明：设置生物的内置能力组开关，并由底层标记状态及同步；需要已有标签条件组件，编辑预制体时跳过。此开关不表示能力当前已激活。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityGroupId, bOpen
local component = self:GetComponent("BaseState")
if component then
    component:SetAbilityGroupState(abilityGroupId, bOpen)
end
```

## GetAbilityGroupState

- 参数及类型：
  - abilityGroupId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力组ID，见EDefaultAbilityGroupID（0～3）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回组开关boolean；没有生物对象时返回false；编辑预制体时返回nil；越界组ID会触发底层断言，断言禁用时返回false。
- 该方法的其他说明：查询生物内置能力组的启用开关；不判断该组内各能力是否满足标签条件或正在执行。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityGroupId
local component = self:GetComponent("BaseState")
if component then
    local result = component:GetAbilityGroupState(abilityGroupId)
end
```

## SetAbilityState

- 参数及类型：
  - abilityId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力ID，见EDefaultAbilityID（0～40）。
  - bOpen:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用能力，false禁用。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：调用底层设置后返回true；没有生物对象或编辑预制体时返回nil。true不表示能力已激活或同步完成；现有元数据未声明返回类型。
- 该方法的其他说明：设置生物的单个内置能力开关，并由底层标记状态及同步；需要标签条件组件，编辑预制体时跳过。启用后仍受所属组与标签条件限制。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityId, bOpen
local component = self:GetComponent("BaseState")
if component then
    component:SetAbilityState(abilityId, bOpen)
end
```

## GetAbilityState

- 参数及类型：
  - abilityId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力ID，见EDefaultAbilityID（0～40）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回能力开关boolean；没有生物对象时返回false；编辑预制体时返回nil；越界能力ID会触发底层断言，断言禁用时返回false。
- 该方法的其他说明：查询生物单个内置能力的启用开关；不判断所属组、标签条件或能力当前执行状态。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityId
local component = self:GetComponent("BaseState")
if component then
    local result = component:GetAbilityState(abilityId)
end
```
