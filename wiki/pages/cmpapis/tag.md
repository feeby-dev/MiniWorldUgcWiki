> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/tag.html>（抓取于 2026-11-04）

# 标签组件接口 `Tag`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [AddTag(...)](#addtag) | 添加标签 |
| 2 | [DeleteTag(...)](#deletetag) | 删除标签 |
| 3 | [ClearTag(...)](#cleartag) | 清空标签 |
| 4 | [HasTag(...)](#hastag) | 查找标签 |
| 5 | [GetTag(...)](#gettag) | 获取标签 |

## AddTag

- 参数及类型：
  - tags:**`Mini.Tag`** 标签字符串或数组；仅含字母、数字、下划线和点。
  - icount:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 引用计数，默认1；小于等于0按1处理。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 至少一个字符串标签被底层添加时返回true（包含已有标签计数增加）；方块对象、无组件、标签无法转换或没有可添加项时返回false。
- 该方法的其他说明：给非方块对象添加一个或多个标签的引用计数，已有同名标签则累加；首次访问可能创建底层标签组件。仅处理不含非法字符的字符串，部分成功即返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, icount
local component = self:GetComponent("Tag")
if component then
    local result = component:AddTag(tags, icount)
end
```

## DeleteTag

- 参数及类型：
  - tags:**`Mini.Tag`** 要删除的标签字符串或数组。
  - icount:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 删除的引用计数，默认0；小于等于0完整删除。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 至少一个指定标签存在且被底层处理时为true，不代表所有标签都存在或均已完全移除；方块、无组件、输入无法转换或全未命中时为false。
- 该方法的其他说明：从非方块对象删除一个或多个标签的引用计数；计数减至0时移除标签。首次访问可能创建底层标签组件，任一标签存在并被处理即返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, icount
local component = self:GetComponent("Tag")
if component then
    local result = component:DeleteTag(tags, icount)
end
```

## ClearTag

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 底层标签组件存在并调用Clear后返回nil；方块对象或组件不可用时返回false。现有Mini.Bool声明保留，实际成功分支不是true。
- 该方法的其他说明：清空非方块对象的所有标签及引用计数；首次访问可能创建底层标签组件。当前成功分支调用void接口，不返回成功布尔值。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Tag")
if component then
    local result = component:ClearTag()
end
```

## HasTag

- 参数及类型：
  - tags:**`Mini.Tag`** 要查找的标签字符串或数组。
  - mathcmode:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 匹配方式：1（All）全部，2（Any）任意，必填。
  - bexactmatch:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true精确匹配，false前缀匹配，必填。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 符合所选全部/任意及精确/前缀规则时为true；未命中、标签为空或无法转换、匹配方式非number、精确标志非boolean、方块预制编辑对象或无组件时为false。
- 该方法的其他说明：查询对象标签是否按全部或任意条件命中；非方块首次访问可能创建标签组件，运行时方块查询道具配置标签，编辑中的方块预制对象不支持。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, mathcmode, bexactmatch
local component = self:GetComponent("Tag")
if component then
    local result = component:HasTag(tags, mathcmode, bexactmatch)
end
```

## GetTag

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Array`**（元素类型：**`Mini.Tag`**） 非方块有标签时返回字符串数组table，顺序未保证；无标签或无组件时返回nil。方块预制编辑对象返回nil，其他方块转发Service.Item:GetTags的数组或nil。
- 该方法的其他说明：获取标签名称列表，不返回引用计数；非方块首次访问可能创建标签组件，运行时方块返回道具配置标签。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Tag")
if component then
    local result = component:GetTag()
end
```
