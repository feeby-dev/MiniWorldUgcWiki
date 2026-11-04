> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/citygen.html>（抓取于 2026-11-04）

# 城市生成组件接口 `CityGen`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [FindCity(...)](#findcity) | 查找城镇 |

## FindCity

- 参数及类型：
  - uin:**`Mini.Player`** 玩家数值Uin，不接受玩家对象。
  - range:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 搜索范围，单位格，须大于0。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true表示底层已受理搜索，或世界不支持查找而已发送未找到提示，不表示找到了城镇。参数无效、无玩家/世界/城镇管理器、远端世界或所需区块提供器缺失时返回false。
- 该方法的其他说明：以指定玩家在其当前世界中的位置为中心请求查找城镇，并走现有结果提示路径；不生成城镇，也不使用组件宿主世界代替玩家世界。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：uin, range
local component = self:GetComponent("CityGen")
if component then
    local result = component:FindCity(uin, range)
end
```
