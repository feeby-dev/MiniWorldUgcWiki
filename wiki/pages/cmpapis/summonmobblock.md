> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/summonmobblock.html>（抓取于 2026-11-04）

# 召唤生物方块组件接口 `SummonMobBlock`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SummonAt(...)](#summonat) | 召唤生物 |

## SummonAt

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:**`Mini.Mob`** 创建列表首项作为新生物对象 ID 返回；编辑模式、位置格式不符/缺坐标、无地图、原位置为空或创建未返回对象时为 nil。取整后 y<=0 时创建路径拒绝生物，但原方块已被删除。
- 该方法的其他说明：在目标方块位置强制召唤 mobType 指定的生物，忽略检测范围与概率；先播放特效、删除原方块，再尝试创建生物。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = self:GetComponent("SummonMobBlock")
if component then
    local result = component:SummonAt(pos)
end
```
