> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/chest.html>（抓取于 2026-11-04）

# Chest组件接口 `Chest`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [OpenBox(...)](#openbox) | 打开储物箱 |
| 2 | [CloseBox(...)](#closebox) | 关闭储物箱 |
| 3 | [ClearBox(...)](#clearbox) | 清空储物箱 |
| 4 | [SpawnItem(...)](#spawnitem) | 生成物品 |
| 5 | [RemoveItem(...)](#removeitem) | 移除物品 |
| 6 | [PutItem(...)](#putitem) | 放入物品 |
| 7 | [TakeItem(...)](#takeitem) | 取出物品 |
| 8 | [GetGridCount(...)](#getgridcount) | 获取格子数量 |
| 9 | [GetUsedGridCount(...)](#getusedgridcount) | 已使用格子数量 |
| 10 | [GetFreeGridCount(...)](#getfreegridcount) | 剩余空格数量 |

## OpenBox

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：开箱请求成功返回 true；位置缺失、玩家 ID 无效或下游开箱失败为 false；编辑模式为 nil。现有元数据未声明返回槽。
- 该方法的其他说明：按玩家和方块坐标请求打开储物箱；位置各轴向下取整，不读取 pos.worldId/mapId，返回值不确认客户端界面最终显示。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId
local component = self:GetComponent("Chest")
if component then
    component:OpenBox(pos, playerId)
end
```

## CloseBox

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：找到玩家且调用 closeContainerAndNotifyUI 后为 true；玩家 ID 无效、玩家或方法不存在为 false；编辑模式为 nil，不等待客户端关闭完成。
- 该方法的其他说明：关闭指定玩家当前打开的容器并通知界面，pos 只是触发器注入占位，不要求玩家打开的是该位置箱子。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId
local component = self:GetComponent("Chest")
if component then
    component:CloseBox(pos, playerId)
end
```

## ClearBox

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：找到容器并执行 clear 后为 true；位置无效、世界或容器不存在等失败为 false；编辑模式为 nil。
- 该方法的其他说明：清空目标位置储物箱；坐标向下取整，世界按 pos.worldId、pos.mapId、组件对象世界、当前主机世界依次回退。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = self:GetComponent("Chest")
if component then
    component:ClearBox(pos)
end
```

## SpawnItem

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 生成数量，大于0。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 正常下游调用返回实际加入数量（可能为 0）；位置/数量检查失败或道具禁止脚本使用为 false；资源转换失败、世界/容器不存在或编辑模式等情况为 nil。
- 该方法的其他说明：向目标位置储物箱凭空加入道具，不扣除任何玩家背包；请求数量须大于 0，实际加入量受容器容量等条件限制。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, itemType, count
local component = self:GetComponent("Chest")
if component then
    local result = component:SpawnItem(pos, itemType, count)
end
```

## RemoveItem

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 移除数量，大于0。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 实际 Lua 返回 boolean：找到容器并调用移除为 true，位置/数量/资源/世界/容器无效等为 false；编辑模式为 nil。原 Mini.Number 返回槽保留，true 不表示移除了请求数量。
- 该方法的其他说明：从目标位置储物箱按道具类型移除请求数量；本函数实际透传下游执行标志，不返回实际移除数量。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, itemType, count
local component = self:GetComponent("Chest")
if component then
    local result = component:RemoveItem(pos, itemType, count)
end
```

## PutItem

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 放入数量，大于0，受持有量和箱子容量限制。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回实际入箱数量（正数）；位置/参数/资源检查失败、无持有量或未实际入箱时为 false；编辑模式为 nil。数量不代表玩家背包实际扣除已核验。
- 该方法的其他说明：先向目标储物箱加入玩家持有的道具，再请求从玩家背包扣除实际入箱数量；未检查扣除结果，不保证完整转移成功。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId, itemType, count
local component = self:GetComponent("Chest")
if component then
    local result = component:PutItem(pos, playerId, itemType, count)
end
```

## TakeItem

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 取出数量，大于0，受存量和背包空间限制。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回实际加入玩家背包的数量（正数）；位置/参数/资源检查失败、无空间/存量或未实际加入时为 false；编辑模式为 nil。数量不代表箱内实际扣除已核验。
- 该方法的其他说明：按请求量、背包剩余容量和箱内存量的最小值尝试给玩家道具，再请求从箱内扣除实际给出量；未检查箱内扣除结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId, itemType, count
local component = self:GetComponent("Chest")
if component then
    local result = component:TakeItem(pos, playerId, itemType, count)
end
```

## GetGridCount

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 原样返回 maxgridcount；预设枚举为 5、10、30、60。没有额外的容器存在性检查。
- 该方法的其他说明：读取类型级 maxgridcount 属性，不按 pos 查询实际容器；pos 是触发器注入占位且被忽略。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = self:GetComponent("Chest")
if component then
    local result = component:GetGridCount(pos)
end
```

## GetUsedGridCount

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回扫描范围内道具 ID 非 0 且数量大于 0 的格子数；位置无效或首格查询失败为 0，不区分空箱与查询失败。
- 该方法的其他说明：按目标位置查询被道具占用的格子数量；最多扫描索引 0～199，遇到首个无效格子或查询失败即停止。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = self:GetComponent("Chest")
if component then
    local result = component:GetUsedGridCount(pos)
end
```

## GetFreeGridCount

- 参数及类型：
  - pos:未声明 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回扫描范围内剩余空格数；位置无效或首格查询失败为 0，不区分满箱与查询失败。
- 该方法的其他说明：按扫描得到的总格数减去已占用格数计算空格，最小为 0；最多扫描索引 0～199，首个无效格子或查询失败时停止。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = self:GetComponent("Chest")
if component then
    local result = component:GetFreeGridCount(pos)
end
```
