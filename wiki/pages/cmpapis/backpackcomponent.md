> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/backpackcomponent.html>（抓取于 2026-11-04）

# 背包组件接口 `BackpackComponent`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetAvaterEquipModel(...)](#setavaterequipmodel) | 按道具配置设置外观部位 |

## SetAvaterEquipModel

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar部位ID，0（BODY）至10（SKIN）。
  - itemid:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 用于提供AvatarPartID的道具配置ID。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 找到Actor和ToolDef且已调用外观管理器时为true，即使管理器拒绝部位也仍为true；Actor或ToolDef不存在时为false。
- 该方法的其他说明：将道具定义的AvatarPartID加11000000组装为newModel资源，以优先级11提交给对象的指定Avatar部位。 只提交外观，不修改背包格子或装备道具；管理器按优先级刷新并按底层条件广播，最终显示取决于资源加载和部位有效性。 本函数未转发管理器SetAvatarModel的失败结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, itemid
local component = self:GetComponent("BackpackComponent")
if component then
    local result = component:SetAvaterEquipModel(index, itemid)
end
```
