> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/uibillboard.html>（抓取于 2026-11-04）

# 显示板组件接口 `UIBillboard`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetVisible(...)](#setvisible) | 设置显示状态 |
| 2 | [IsVisible(...)](#isvisible) | 是否可见 |
| 3 | [GetType(...)](#gettype) | 获取显示板类型 |
| 4 | [GetInterface(...)](#getinterface) | 获取显示板界面 |
| 5 | [SetWidth(...)](#setwidth) | 设置宽度 |
| 6 | [SetHeight(...)](#setheight) | 设置高度 |
| 7 | [SetBackgroundOpacity(...)](#setbackgroundopacity) | 设置底板不透明度 |
| 8 | [SetOverallOpacity(...)](#setoverallopacity) | 设置整体不透明度 |
| 9 | [SmoothChangeAttr(...)](#smoothchangeattr) | 平滑改变显示板属性 |
| 10 | [SetLight(...)](#setlight) | 设置发光强度 |
| 11 | [SetDisplayDistance(...)](#setdisplaydistance) | 设置显示距离 |
| 12 | [SetBackgroundColor(...)](#setbackgroundcolor) | 设置底板颜色 |
| 13 | [SetOverallColor(...)](#setoverallcolor) | 设置整体颜色 |

## SetVisible

- 参数及类型：
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 是否显示，true显示、false隐藏。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数为 boolean 并写入 defaultVisible 时返回 true；否则返回 false。
- 该方法的其他说明：设置默认显示状态，已启动时请求刷新表现；最终是否可见还受编辑器隐藏、显示距离和面板就绪状态影响。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：visible
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetVisible(visible)
end
```

## IsVisible

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) defaultVisible 不为 false 且未被编辑器隐藏时返回 true，否则返回 false。
- 该方法的其他说明：查询 defaultVisible 与编辑器隐藏标记组合出的逻辑可见状态，不检查面板创建结果或摄像机距离。
- 具体使用案例如下：

```lua
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:IsVisible()
end
```

## GetType

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 原样返回 contentType；正常枚举为 0 图片、1 文字、2 进度条、3 自定义界面。
- 该方法的其他说明：读取当前 contentType 属性，不进行类型切换或面板创建。
- 具体使用案例如下：

```lua
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:GetType()
end
```

## GetInterface

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.String`**](../introduction/componentattr.md#mini-string) contentType 为 Interface（3）且 uiProjectId 为非空字符串时返回该字符串；其他情况返回 nil。
- 该方法的其他说明：读取界面类型显示板绑定的非空 UI 工程 ID，不检查工程资源是否存在或界面是否已创建。
- 具体使用案例如下：

```lua
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:GetInterface()
end
```

## SetWidth

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 宽度（米），0～200，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示板宽度属性，数值截断到 0～200 米；提交 Host 的显示尺寸换算后四舍五入到厘米，最小为 1 厘米，已启动时请求刷新。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetWidth(state)
end
```

## SetHeight

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 高度（米），0～200，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示板高度属性，数值截断到 0～200 米；提交 Host 的显示尺寸换算后四舍五入到厘米，最小为 1 厘米，已启动时请求刷新。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetHeight(state)
end
```

## SetBackgroundOpacity

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 底板不透明度（%），0～100，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置底板不透明度并请求刷新表现；数值截断到 0～100，0 为透明，100 为不透明。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetBackgroundOpacity(state)
end
```

## SetOverallOpacity

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 整体不透明度（%），0～100，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示板整体不透明度并请求刷新表现；数值截断到 0～100，0 为透明，100 为不透明。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetOverallOpacity(state)
end
```

## SmoothChangeAttr

- 参数及类型：
  - property:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 属性：11底板不透明度、12整体不透明度、13发光。
  - time:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 动画时长（秒），小于等于0时立即应用。
  - ptype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 1增加、2减少，其他有效数值设为目标。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 变化量或目标值；不透明度0～100，发光0～2。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数或属性不支持、发光模式不符时返回 false；无 Host 时记录目标后返回 true；已有 Host 时返回动画调用结果或 false。动画调用前已写入目标，false 不保证属性未改变。
- 该方法的其他说明：按线性动画修改整体不透明度、底板不透明度或自发光强度；先记录截断后的目标值，同一属性的新调用替换旧动画。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：property, time, ptype, value
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SmoothChangeAttr(property, time, ptype, value)
end
```

## SetLight

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 发光强度，0～2，仅自发光模式有效。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数为 number 且为自发光模式时写入属性并返回 true；参数类型错误或非自发光模式返回 false。
- 该方法的其他说明：仅在自发光模式 Emissive（1）下设置发光强度，并请求刷新生成内容；数值截断到 0～2。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetLight(state)
end
```

## SetDisplayDistance

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 显示距离上限（米），1～64，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示距离上限，数值截断到 1～64 米；已启动时请求更新 Host 可见距离，内部换算为厘米。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetDisplayDistance(state)
end
```

## SetBackgroundColor

- 参数及类型：
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) RGB/ARGB颜色数值（0～0xFFFFFFFF）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 数值在允许范围内并转换、写入属性时返回 true；非 number 或范围外返回 false。
- 该方法的其他说明：设置底板颜色并请求刷新；颜色数值先向下取整，不接受十六进制字符串或 Mini.Color 对象。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetBackgroundColor(value)
end
```

## SetOverallColor

- 参数及类型：
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) RGB/ARGB颜色数值（0～0xFFFFFFFF）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 数值在允许范围内并转换、写入属性时返回 true；非 number 或范围外返回 false。
- 该方法的其他说明：设置显示板整体颜色并请求刷新；颜色数值先向下取整，不接受十六进制字符串或 Mini.Color 对象。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("UIBillboard")
if component then
    local result = component:SetOverallColor(value)
end
```
