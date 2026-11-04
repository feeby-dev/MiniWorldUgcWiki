> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/model.html>（抓取于 2026-11-04）

# 模型组件接口 `Model`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [AddAvatarPartModel(...)](#addavatarpartmodel) | 添加Avatar部件 |
| 2 | [AlterAvatarPartColor(...)](#alteravatarpartcolor) | AlterAvatarPartColor |
| 3 | [AddAnchorMeshItemWithParam(...)](#addanchormeshitemwithparam) | 按挂点新增子部件 |
| 4 | [HasAnchorMesh(...)](#hasanchormesh) | 检查挂点子部件 |
| 5 | [SetSkinAnchorItemModel(...)](#setskinanchoritemmodel) | 设置肤色子部件模型 |
| 6 | [GetAnchorMeshIdByType(...)](#getanchormeshidbytype) | 获取挂点子部件索引 |
| 7 | [GetAllAnchorMeshItem(...)](#getallanchormeshitem) | GetAllAnchorMeshItem |
| 8 | [SetNeedUpdateSkinEffect(...)](#setneedupdateskineffect) | 设置皮肤特效更新 |
| 9 | [SetNeedUpdateRenderYawOffset(...)](#setneedupdaterenderyawoffset) | 设置渲染朝向更新 |
| 10 | [SetNeedUpdateLookUp(...)](#setneedupdatelookup) | 设置头部视线更新 |
| 11 | [SetVisibility(...)](#setvisibility) | 设置模型可见性 |
| 12 | [GetBonePositionByName(...)](#getbonepositionbyname) | 获取骨骼世界坐标 |
| 13 | [SetSubMeshVisible(...)](#setsubmeshvisible) | 设置身体子网格可见性 |
| 14 | [SetCustomModel(...)](#setcustommodel) | 设置自定义模型启用 |
| 15 | [SetAnchorMeshColor(...)](#setanchormeshcolor) | 设置子部件染色 |
| 16 | [SetAnchorMeshVisiblity(...)](#setanchormeshvisiblity) | 设置子部件可见性 |
| 17 | [GetModelData(...)](#getmodeldata) | 获取完整模型数据 |
| 18 | [SetAnchorMeshGroup(...)](#setanchormeshgroup) | SetAnchorMeshGroup |
| 19 | [GetModel(...)](#getmodel) | 获取模型 |
| 20 | [SetModel(...)](#setmodel) | 设置模型 |
| 21 | [GetColor(...)](#getcolor) | 获取颜色 |
| 22 | [SetColor(...)](#setcolor) | 设置颜色 |
| 23 | [GetAlpha(...)](#getalpha) | 获取材质透明度 |
| 24 | [SetAlpha(...)](#setalpha) | 设置材质透明度 |
| 25 | [PlayAni(...)](#playani) | 播放动画 |
| 26 | [AddAnchorMeshItemForTrigger(...)](#addanchormeshitemfortrigger) | 新增子部件 |
| 27 | [RemoveAnchorMeshItemByBoneName(...)](#removeanchormeshitembybonename) | 删除子部件（骨骼） |
| 28 | [RemoveAnchorMeshItemByName(...)](#removeanchormeshitembyname) | 删除子部件（部件名） |
| 29 | [RemoveAnchorMeshItem(...)](#removeanchormeshitem) | 删除子部件（编号） |
| 30 | [SetAnchorMeshItemAttribute(...)](#setanchormeshitemattribute) | 修改子部件 |
| 31 | [SetSubModelVisible(...)](#setsubmodelvisible) | 设置子模型可见性 |
| 32 | [SetMatVector2f(...)](#setmatvector2f) | SetMatVector2f |
| 33 | [SetMatVector3f(...)](#setmatvector3f) | 设置材质三维向量 |
| 34 | [SetMatVector4f(...)](#setmatvector4f) | SetMatVector4f |
| 35 | [SetMatColor(...)](#setmatcolor) | 设置材质颜色属性 |
| 36 | [SetMatFloat(...)](#setmatfloat) | 设置材质数值属性 |
| 37 | [SetMatBool(...)](#setmatbool) | 设置材质布尔属性 |
| 38 | [SetMatTexture(...)](#setmattexture) | 设置材质贴图属性 |
| 39 | [GetMatColor(...)](#getmatcolor) | 获取材质颜色属性 |
| 40 | [GetMatFloat(...)](#getmatfloat) | 获取材质数值属性 |
| 41 | [GetMatBool(...)](#getmatbool) | 获取材质布尔属性 |
| 42 | [GetMatVector2f(...)](#getmatvector2f) | GetMatVector2f |
| 43 | [GetMatVector3f(...)](#getmatvector3f) | 获取材质三维向量 |
| 44 | [GetMatVector4f(...)](#getmatvector4f) | GetMatVector4f |
| 45 | [IsMatInited(...)](#ismatinited) | 查询材质初始化状态 |

## AddAvatarPartModel

- 参数及类型：
  - ePart:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar部位编号，见Avatar_Parts枚举。
  - idModel:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar模型ID；非正值用于隐藏部件。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：请求给角色身体添加Avatar模型部件，底层关闭额外检查；需要对象、模型组件及绑定存在，不等待加载，不返回结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：ePart, idModel
local component = self:GetComponent("Model")
if component then
    component:AddAvatarPartModel(ePart, idModel)
end
```

## AlterAvatarPartColor

- 参数及类型：
  - idModel:未声明
  - ePart:未声明
  - aMaskToColors:未声明
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：idModel, ePart, aMaskToColors
local component = self:GetComponent("Model")
if component then
    component:AlterAvatarPartColor(idModel, ePart, aMaskToColors)
end
```

## AddAnchorMeshItemWithParam

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 模型资源串，如UGCPackage_s_资源ID或mob_3101。
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 挂点编号，见GunAnchorType或AvatarAnchorType。
  - partType:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 部件类型：0普通，1 Avatar。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回新增部件从1开始的编号，亦为追加后的部件数量；缺少对象、组件或实体导致追加失败时返回0。
- 该方法的其他说明：追加子部件后依次设置类型、挂点和模型；编号只代表新增的数据项，不保证挂点有效或资源已加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr, anchorId, partType
local component = self:GetComponent("Model")
if component then
    local result = component:AddAnchorMeshItemWithParam(modelStr, anchorId, partType)
end
```

## HasAnchorMesh

- 参数及类型：
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 枪械或Avatar挂点编号。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 存在至少一个匹配项返回true；参数无效、未找到或缺少对象/组件返回false。
- 该方法的其他说明：检查子部件记录中是否存在指定挂点，不证明当前可见或完成加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：anchorId
local component = self:GetComponent("Model")
if component then
    local result = component:HasAnchorMesh(anchorId)
end
```

## SetSkinAnchorItemModel

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 贴图模型资源串；空字符串恢复原贴图。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：更新已有SKIN挂点贴图部件并请求异步换图，不新增部件；缺少对象或组件时不执行，无返回值，不保证加载成功。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr
local component = self:GetComponent("Model")
if component then
    component:SetSkinAnchorItemModel(modelStr)
end
```

## GetAnchorMeshIdByType

- 参数及类型：
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 枪械或Avatar挂点编号。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回首个匹配项从0开始的索引；参数无效、未找到或缺少对象/组件时返回-1。
- 该方法的其他说明：读取首个匹配挂点的底层索引，从0开始；传给本组件大多数子部件修改接口前须加1。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：anchorId
local component = self:GetComponent("Model")
if component then
    local result = component:GetAnchorMeshIdByType(anchorId)
end
```

## GetAllAnchorMeshItem

- 参数及类型：无
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Model")
if component then
    component:GetAllAnchorMeshItem()
end
```

## SetNeedUpdateSkinEffect

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用皮肤特效更新，false关闭。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置角色身体的皮肤特效更新开关；依赖对象、模型组件、绑定及身体，不代表立即刷新或同步完成，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = self:GetComponent("Model")
if component then
    component:SetNeedUpdateSkinEffect(flag)
end
```

## SetNeedUpdateRenderYawOffset

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用渲染朝向更新，false关闭。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置角色身体的渲染朝向偏移更新开关，启用时还将现有主模型局部旋转清零；缺少对象、组件、绑定或身体时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = self:GetComponent("Model")
if component then
    component:SetNeedUpdateRenderYawOffset(flag)
end
```

## SetNeedUpdateLookUp

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许头部视线更新，false关闭。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置角色身体的头部视线更新开关；实际执行还受动画能否转头等条件影响，缺少对象、组件、绑定或身体时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = self:GetComponent("Model")
if component then
    component:SetNeedUpdateLookUp(flag)
end
```

## SetVisibility

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏。
  - forceSet:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 强制设置，默认false；同值仍会跳过。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置模型可见性；同值时提前返回。非单机路径在编辑器隐藏期间请求显示时只记录状态，组件禁用时底层可能不应用，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, forceSet
local component = self:GetComponent("Model")
if component then
    component:SetVisibility(value, forceSet)
end
```

## GetBonePositionByName

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 主模型中的真实骨骼名称。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 首个返回值为是否找到骨骼；成功还返回原生世界坐标X/Y/Z，失败时为false,0,0,0。缺少对象、组件、绑定、主模型、骨架或骨骼均视为失败；后3个返回值未单独声明类型槽。
- 该方法的其他说明：查询主模型骨骼的原生世界坐标；需有主模型与蒙皮骨架。本函数不做除100换算，实际共返回成功标志及X/Y/Z三个数值，当前单返回槽仅声明首个标志。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name
local component = self:GetComponent("Model")
if component then
    local result = component:GetBonePositionByName(name)
end
```

## SetSubMeshVisible

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 角色身体的子网格名称。
  - isshow:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏，默认false。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 存在目标网格时返回身体显示接口结果；名称类型错误、无对象或找不到网格时返回false。
- 该方法的其他说明：先检查角色身体是否存在该子网格，再请求设置其显示状态；不修改子部件组中的visibility。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name, isshow
local component = self:GetComponent("Model")
if component then
    local result = component:SetSubMeshVisible(name, isshow)
end
```

## SetCustomModel

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用自定义模型，false禁用。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 布尔参数且调用到模型组件时返回true；缺少对象或组件时返回false；参数类型错误时实际返回nil。
- 该方法的其他说明：设置模型组件启用状态，不代表资源已经加载或模型当前可见。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("Model")
if component then
    local result = component:SetCustomModel(value)
end
```

## SetAnchorMeshColor

- 参数及类型：
  - r:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 红通道，通常0～1。
  - g:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 绿通道，通常0～1。
  - b:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 蓝通道，通常0～1。
  - iMesh:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始，0不表示全部。
  - ePart:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar部位编号。
  - idModel:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 原贴图与遮罩使用的Avatar模型ID。
  - iMask:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 染色遮罩编号：1、2、3。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：请求设置指定子部件的一个遮罩染色区域；参数均须为数字，缺少组件/实体或编号越界时不执行，不保证贴图处理或最终显示完成，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：r, g, b, iMesh, ePart, idModel, iMask
local component = self:GetComponent("Model")
if component then
    component:SetAnchorMeshColor(r, g, b, iMesh, ePart, idModel, iMask)
end
```

## SetAnchorMeshVisiblity

- 参数及类型：
  - iMesh:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0表示全部。
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：记录并请求应用指定或全部子部件的可见性；加载期间可延后应用，Avatar项经身体Avatar组件处理，其他项更新绑定物体，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：iMesh, visible
local component = self:GetComponent("Model")
if component then
    component:SetAnchorMeshVisiblity(iMesh, visible)
end
```

## GetModelData

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 返回紧凑JSON字符串；底层无组件数据时为空字符串，缺少对象或模型组件时返回nil。
- 该方法的其他说明：读取包含运行期间已写入修改的模型组件JSON数据，不等待异步加载，也不证明客户端最终显示状态。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Model")
if component then
    local result = component:GetModelData()
end
```

## SetAnchorMeshGroup

- 参数及类型：
  - value:未声明
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("Model")
if component then
    component:SetAnchorMeshGroup(value)
end
```

## GetModel

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 返回模型资源串；未取得对象或模型组件时返回 nil。
- 该方法的其他说明：读取当前模型组件记录的资源标识字符串，不等待模型加载完成。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Model")
if component then
    local result = component:GetModel()
end
```

## SetModel

- 参数及类型：
  - value:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 类型_标识形式的模型资源串，如mob_3101或itemprefab_预制ID。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：按模型资源串设置对象模型；会清空材质和子部件缓存，模型串改变时先移除旧子部件。资源加载与最终显示另行完成；本声明未开放实际返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("Model")
if component then
    component:SetModel(value)
end
```

## GetColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
- 返回值及类型：
  - result:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) 返回小写 0xrrggbb 字符串；索引越界时为 0xffffff，未取得对象或模型组件时为 nil。
- 该方法的其他说明：读取指定材质的 RGB 颜色并转换为十六进制字符串；实际返回字符串，沿用现有 Mini.Color 类型槽。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = self:GetComponent("Model")
if component then
    local result = component:GetColor(index)
end
```

## SetColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - value:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) RGB数值、十六进制串或{r,g,b}，通道0～255，忽略Alpha。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置材质 RGB 颜色，Alpha 固定为 1；编号 0 或合并子网格模型会设置全部材质。参数错误时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, value
local component = self:GetComponent("Model")
if component then
    component:SetColor(index, value)
end
```

## GetAlpha

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回 0～1 的材质不透明度；索引越界时底层返回 0，未取得对象或模型组件时返回 1.0。
- 该方法的其他说明：读取指定材质的不透明度，不等待模型加载；0 全透明，1 完全不透明。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = self:GetComponent("Model")
if component then
    local result = component:GetAlpha(index)
end
```

## SetAlpha

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 不透明度，0透明、1不透明；超范围截断。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置材质不透明度，底层将数值截断至 0～1；模型加载期间可先记录，最终表现受材质支持情况影响，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, value
local component = self:GetComponent("Model")
if component then
    component:SetAlpha(index, value)
end
```

## PlayAni

- 参数及类型：
  - tag:**`Mini.ModelAction`** 模型动画名称或编号。
  - speed:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 播放速度倍率，1为原速。
  - isLoop:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true循环播放，false单次播放。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：将动画标识转换为字符串后请求角色播放动画；循环参数转换为角色动画循环模式。实际布尔返回值未在本声明中开放，不代表动画已显示。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tag, speed, isLoop
local component = self:GetComponent("Model")
if component then
    component:PlayAni(tag, speed, isLoop)
end
```

## AddAnchorMeshItemForTrigger

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 子部件模型资源串，如mob_3101。
  - boneName:**`Mini.SkeletonPoint`** 骨骼挂点名称；为空时使用头部挂点。
  - pos:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 挂点相对位置{x,y,z}，场景单位；省略不设置。
  - scale:**`Mini.Scale`** 各轴缩放{x,y,z}，1为原大小；省略不设置。
  - rotate:**`Mini.Rotation`** 局部欧拉角{x,y,z}，单位度；省略不设置。
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 子部件名称，允许重名；省略时自动命名。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：追加一个子部件并设置模型、挂点及局部变换；非空挂点名交给底层校验，空挂点名改用头部挂点。无返回值，追加成功不代表模型已加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr, boneName, pos, scale, rotate, partName
local component = self:GetComponent("Model")
if component then
    component:AddAnchorMeshItemForTrigger(modelStr, boneName, pos, scale, rotate, partName)
end
```

## RemoveAnchorMeshItemByBoneName

- 参数及类型：
  - boneName:**`Mini.SkeletonPoint`** 需要删除的骨骼挂点名称。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：删除骨骼挂点名完全匹配的所有子部件，并提交部件变更；无匹配时不删除，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：boneName
local component = self:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItemByBoneName(boneName)
end
```

## RemoveAnchorMeshItemByName

- 参数及类型：
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 需要删除的子部件名称；重名项一起删除。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：删除部件标识完全匹配的所有子部件，并提交部件变更；重名部件会一起删除，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：partName
local component = self:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItemByName(partName)
end
```

## RemoveAnchorMeshItem

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0删除全部。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：按当前顺序删除子部件；小于等于 0 时删除全部，大于 0 时删除指定编号，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = self:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItem(index)
end
```

## SetAnchorMeshItemAttribute

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0修改全部。
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 子部件模型资源串，如mob_3101。
  - boneName:**`Mini.SkeletonPoint`** 骨骼挂点名称；为空时保留原挂点。
  - pos:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 挂点相对位置{x,y,z}，场景单位；省略保留原值。
  - scale:**`Mini.Scale`** 各轴缩放{x,y,z}，1为原大小；省略保留原值。
  - rotate:**`Mini.Rotation`** 局部欧拉角{x,y,z}，单位度；省略保留原值。
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 子部件名称，允许重名；省略保留原名。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：修改已有子部件的模型、名称与局部变换；编号小于等于 0 时遍历全部。非空骨骼名提交底层校验，空值保留原挂点；不新增部件，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, modelStr, boneName, pos, scale, rotate, partName
local component = self:GetComponent("Model")
if component then
    component:SetAnchorMeshItemAttribute(index, modelStr, boneName, pos, scale, rotate, partName)
end
```

## SetSubModelVisible

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 当前模型中的子模型名称。
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示、false隐藏；兼容字符串true/false。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：记录指定子模型名称的可见性并请求更新，主模型加载期间延后应用；实际布尔返回值未在本声明中开放，true 仅表示已提交给模型组件。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name, visible
local component = self:GetComponent("Model")
if component then
    component:SetSubModelVisible(name, visible)
end
```

## SetMatVector2f

- 参数及类型：
  - index:未声明
  - key:未声明
  - valueTable:未声明
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = self:GetComponent("Model")
if component then
    component:SetMatVector2f(index, key, valueTable)
end
```

## SetMatVector3f

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器三维向量属性名。
  - valueTable:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 三维向量{x,y,z}，单位由着色器属性定义。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置材质着色器三维向量，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = self:GetComponent("Model")
if component then
    component:SetMatVector3f(index, key, valueTable)
end
```

## SetMatVector4f

- 参数及类型：
  - index:未声明
  - key:未声明
  - valueTable:未声明
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = self:GetComponent("Model")
if component then
    component:SetMatVector4f(index, key, valueTable)
end
```

## SetMatColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器颜色属性名。
  - valueTable:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) RGBA颜色表{r,g,b,a}，四通道必填，通常0～255。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置材质着色器RGBA颜色，需先等待IsMatInited()为true；加载期间底层拒绝设置。参数类型错误或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = self:GetComponent("Model")
if component then
    component:SetMatColor(index, key, valueTable)
end
```

## SetMatFloat

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器数值属性名。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 属性数值，单位和范围由着色器定义。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置材质着色器数值属性，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = self:GetComponent("Model")
if component then
    component:SetMatFloat(index, key, value)
end
```

## SetMatBool

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器关键字名称。
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用关键字，false关闭。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置材质着色器布尔关键字，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = self:GetComponent("Model")
if component then
    component:SetMatBool(index, key, value)
end
```

## SetMatTexture

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 非空的着色器贴图属性名。
  - value:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 贴图标识：8_云资源两段ID、0_内置UI资源ID或本地资源路径。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：请求设置和加载材质贴图，需先等待IsMatInited()为true；参数错误、名称/资源为空、仍在加载或缺少对象/组件时不执行，不保证异步加载成功，底层返回值不向上传递。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = self:GetComponent("Model")
if component then
    component:SetMatTexture(index, key, value)
end
```

## GetMatColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器颜色属性名。
- 返回值及类型：
  - result:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) 返回含r/g/b/a的表，底层归一化通道各乘255，不取整；编号越界或未找到属性时四通道均为255。参数类型错误或缺少对象/组件时返回nil。
- 该方法的其他说明：先读组件记录的颜色属性，客户端可回退读取材质；实际返回普通Lua表{r,g,b,a}，使用Mini.Color描述同形颜色数据，不构造Mini.Color实例。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = self:GetComponent("Model")
if component then
    local result = component:GetMatColor(index, key)
end
```

## GetMatFloat

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器数值属性名。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回记录或材质中的数值；编号越界或未找到属性时为1.0，参数类型错误或缺少对象/组件时返回nil。
- 该方法的其他说明：先读组件记录的数值属性，客户端可回退读取材质。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = self:GetComponent("Model")
if component then
    local result = component:GetMatFloat(index, key)
end
```

## GetMatBool

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器关键字名称。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回关键字状态；编号越界、关键字不存在或未启用时为false，参数类型错误或缺少对象/组件时为nil。
- 该方法的其他说明：先读组件记录的布尔关键字，客户端可回退读取材质。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = self:GetComponent("Model")
if component then
    local result = component:GetMatBool(index, key)
end
```

## GetMatVector2f

- 参数及类型：
  - index:未声明
  - key:未声明
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = self:GetComponent("Model")
if component then
    component:GetMatVector2f(index, key)
end
```

## GetMatVector3f

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器三维向量属性名。
- 返回值及类型：
  - result:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 返回含x/y/z的原始数值表；编号越界或未找到属性时各分量均为0，参数类型错误或缺少对象/组件时为nil。
- 该方法的其他说明：先读组件记录的三维向量，客户端可回退读取材质；实际返回普通Lua表{x,y,z}，Mini.Vec3只描述同形数据，不执行坐标换算。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = self:GetComponent("Model")
if component then
    local result = component:GetMatVector3f(index, key)
end
```

## GetMatVector4f

- 参数及类型：
  - index:未声明
  - key:未声明
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = self:GetComponent("Model")
if component then
    component:GetMatVector4f(index, key)
end
```

## IsMatInited

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 底层不再等待模型加载时返回true；仍在等待或缺少对象/组件时返回false。
- 该方法的其他说明：查询模型组件是否结束等待模型加载阶段，可作SetMat系列前置条件；不证明所有异步贴图或最终画面已完成。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Model")
if component then
    local result = component:IsMatInited()
end
```
