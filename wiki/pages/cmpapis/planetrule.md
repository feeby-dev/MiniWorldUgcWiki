> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/planetrule.html>（抓取于 2026-11-04）

# 星球规则组件接口 `PlanetRule`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetVoidNightEnabled(...)](#setvoidnightenabled) | 设置虚空之夜 |
| 2 | [GetVoidNightEnabled(...)](#getvoidnightenabled) | 获取虚空之夜 |

## SetVoidNightEnabled

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许虚空之夜，false禁止，默认true。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) boolean参数且存在World时调用设置并返回true；类型错误或无World时返回nil，无World但类型有效时仍会保存组件开关。
- 该方法的其他说明：保存星球虚空之夜许可开关并写入所属World规则；不会立即开启或结束一次虚空之夜，后续天气逻辑读取该许可。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("PlanetRule")
if component then
    local result = component:SetVoidNightEnabled(value)
end
```

## GetVoidNightEnabled

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 属性恰为false时返回false，其他值（含nil）返回true；组件默认true。
- 该方法的其他说明：读取组件保存的虚空之夜许可开关；不查询当前是否正处于虚空之夜，也不读取World实际天气。
- 具体使用案例如下：

```lua
local component = self:GetComponent("PlanetRule")
if component then
    local result = component:GetVoidNightEnabled()
end
```
