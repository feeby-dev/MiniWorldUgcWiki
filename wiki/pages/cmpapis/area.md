> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/area.html>（抓取于 2026-11-04）

# 区域组件接口 `Area`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetBoxSize(...)](#setboxsize) | 设置区域盒子尺寸 |

## SetBoxSize

- 参数及类型：
  - size:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 盒子尺寸{x,y,z}（格），不含对象缩放。
- 返回值及类型：无（未配置 returnType）。
  - 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。
- 该方法的其他说明：设置对象区域的未缩放盒子三轴大小；写入底层后由区域OnTick按世界缩放、位置更新到AreaManager。 已初始化的底层组件同时更新组件数据并标记脏；不在本调用内确认区域更新完成。 缺少区域组件或向量分量时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：size
local component = self:GetComponent("Area")
if component then
    component:SetBoxSize(size)
end
```
