> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/block.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="方块对象组件接口"></a>
# 方块对象组件接口

本页介绍方块对象中玩家脚本可访问的组件函数和属性。

示例中的 `virObj` 为已取得的游戏对象，组件须已挂载；`GetComponent` 不会自动添加组件。 公开函数调用和属性写入要求组件有效且启用。属性默认值、范围为配置声明，实际读写以组件行为为准。

| 组件 | 标识 | 专用函数数 | 公开属性数 |
|---|---|---|---|
| [模型组件](#component-model) | `Model` | 45 | 2 |
| [标签组件](#component-tag) | `Tag` | 5 | 0 |
| [Chest组件](#component-chest) | `Chest` | 10 | 0 |
| [召唤生物方块组件](#component-summonmobblock) | `SummonMobBlock` | 1 | 4 |

<a id="component-common"></a>
## 通用组件接口

以下成员由组件代理统一提供，也适用于没有专用函数的组件。

| 成员 | 说明 |
|---|---|
| `GetName()` | 返回组件标识。 |
| `GetGameObjectId()` | 返回组件所属对象的ID。 |
| `IsValid()` | 返回组件是否有效。 |
| `IsEnable()` | 返回组件是否启用。 |
| `IsEventEnable(fn)` | 查询指定回调是否允许执行；未提供回调时返回nil。 |
| `IsEnableByPos(x, y, z)` | 读取方块坐标处该组件的启用数据；不支持方块数据时返回false。 |
| `SetEnableByPos(x, y, z, flag)` | 写入方块坐标处该组件的启用数据；无返回值。 |
| `__IsDevComponent()` | 返回是否为开发者组件。 |
| `transform` | 只读的变换组件引用，未提供时为nil。 |

<a id="component-model"></a>
## 模型组件接口 `Model`

为对象添加模型能力，可配置模型、材质、动画等。

<a id="model-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `model` | [**`Mini.Model`**](../introduction/componentattr.md#mini-model) | 读写 | `""` | 模型；当前模型资源标识字符串，默认空串；写入经SetModel清理材质和子部件缓存并请求换模，资源加载与最终显示异步完成，失败分支也可能已产生清理副作用。 |
| `materialCount` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 只读 | `0` | 材质数量；只读的当前模型子网格材质数量；通过GetSubmeshNum读取，缺少对象或模型组件时返回-1，不证明模型已显示。 |

属性访问示例：

```lua
local component = virObj:GetComponent("Model")
if component then
    local currentValue = component.model
    -- value 为按属性类型准备的新值
    component.model = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [AddAvatarPartModel(...)](#model-addavatarpartmodel) | 添加Avatar部件 |
| 2 | [AlterAvatarPartColor(...)](#model-alteravatarpartcolor) | 请求按三个遮罩区域修改 Avatar 部件颜色，贴图可能异步加载；无返回值 |
| 3 | [AddAnchorMeshItemWithParam(...)](#model-addanchormeshitemwithparam) | 按挂点新增子部件 |
| 4 | [HasAnchorMesh(...)](#model-hasanchormesh) | 检查挂点子部件 |
| 5 | [SetSkinAnchorItemModel(...)](#model-setskinanchoritemmodel) | 设置肤色子部件模型 |
| 6 | [GetAnchorMeshIdByType(...)](#model-getanchormeshidbytype) | 获取挂点子部件索引 |
| 7 | [GetAllAnchorMeshItem(...)](#model-getallanchormeshitem) | 按当前顺序收集模型组件中的全部原生子部件数据 |
| 8 | [SetNeedUpdateSkinEffect(...)](#model-setneedupdateskineffect) | 设置皮肤特效更新 |
| 9 | [SetNeedUpdateRenderYawOffset(...)](#model-setneedupdaterenderyawoffset) | 设置渲染朝向更新 |
| 10 | [SetNeedUpdateLookUp(...)](#model-setneedupdatelookup) | 设置头部视线更新 |
| 11 | [SetVisibility(...)](#model-setvisibility) | 设置模型可见性 |
| 12 | [GetBonePositionByName(...)](#model-getbonepositionbyname) | 获取骨骼世界坐标 |
| 13 | [SetSubMeshVisible(...)](#model-setsubmeshvisible) | 设置身体子网格可见性 |
| 14 | [SetCustomModel(...)](#model-setcustommodel) | 设置自定义模型启用 |
| 15 | [SetAnchorMeshColor(...)](#model-setanchormeshcolor) | 设置子部件染色 |
| 16 | [SetAnchorMeshVisiblity(...)](#model-setanchormeshvisiblity) | 设置子部件可见性 |
| 17 | [GetModelData(...)](#model-getmodeldata) | 获取完整模型数据 |
| 18 | [SetAnchorMeshGroup(...)](#model-setanchormeshgroup) | 用 Mini.Array(Mini.CustomData) 替换当前子部件组，并重建属性变更监听；无返回值 |
| 19 | [GetModel(...)](#model-getmodel) | 获取模型 |
| 20 | [SetModel(...)](#model-setmodel) | 设置模型 |
| 21 | [GetColor(...)](#model-getcolor) | 获取颜色 |
| 22 | [SetColor(...)](#model-setcolor) | 设置颜色 |
| 23 | [GetAlpha(...)](#model-getalpha) | 获取材质透明度 |
| 24 | [SetAlpha(...)](#model-setalpha) | 设置材质透明度 |
| 25 | [PlayAni(...)](#model-playani) | 播放动画 |
| 26 | [AddAnchorMeshItemForTrigger(...)](#model-addanchormeshitemfortrigger) | 新增子部件 |
| 27 | [RemoveAnchorMeshItemByBoneName(...)](#model-removeanchormeshitembybonename) | 删除子部件（骨骼） |
| 28 | [RemoveAnchorMeshItemByName(...)](#model-removeanchormeshitembyname) | 删除子部件（部件名） |
| 29 | [RemoveAnchorMeshItem(...)](#model-removeanchormeshitem) | 删除子部件（编号） |
| 30 | [SetAnchorMeshItemAttribute(...)](#model-setanchormeshitemattribute) | 修改子部件 |
| 31 | [SetSubModelVisible(...)](#model-setsubmodelvisible) | 设置子模型可见性 |
| 32 | [SetMatVector2f(...)](#model-setmatvector2f) | 设置材质着色器的2维向量属性；无返回值，底层布尔结果不向上传递 |
| 33 | [SetMatVector3f(...)](#model-setmatvector3f) | 设置材质三维向量 |
| 34 | [SetMatVector4f(...)](#model-setmatvector4f) | 设置材质着色器的4维向量属性；无返回值，底层布尔结果不向上传递 |
| 35 | [SetMatColor(...)](#model-setmatcolor) | 设置材质颜色属性 |
| 36 | [SetMatFloat(...)](#model-setmatfloat) | 设置材质数值属性 |
| 37 | [SetMatBool(...)](#model-setmatbool) | 设置材质布尔属性 |
| 38 | [SetMatTexture(...)](#model-setmattexture) | 设置材质贴图属性 |
| 39 | [GetMatColor(...)](#model-getmatcolor) | 获取材质颜色属性 |
| 40 | [GetMatFloat(...)](#model-getmatfloat) | 获取材质数值属性 |
| 41 | [GetMatBool(...)](#model-getmatbool) | 获取材质布尔属性 |
| 42 | [GetMatVector2f(...)](#model-getmatvector2f) | 读取材质着色器的2维向量属性；先读组件记录，客户端可回退读取材质 |
| 43 | [GetMatVector3f(...)](#model-getmatvector3f) | 获取材质三维向量 |
| 44 | [GetMatVector4f(...)](#model-getmatvector4f) | 读取材质着色器的4维向量属性；先读组件记录，客户端可回退读取材质 |
| 45 | [IsMatInited(...)](#model-ismatinited) | 查询材质初始化状态 |

<a id="model-addavatarpartmodel"></a>
### AddAvatarPartModel

- 参数及类型：
  - ePart:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar部位编号，见Avatar_Parts枚举。
  - idModel:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar模型ID；非正值用于隐藏部件。
- 返回值及类型：未声明。
- 该方法的其他说明：请求给角色身体添加Avatar模型部件，底层关闭额外检查；需要对象、模型组件及绑定存在，不等待加载，不返回结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：ePart, idModel
local component = virObj:GetComponent("Model")
if component then
    component:AddAvatarPartModel(ePart, idModel)
end
```

<a id="model-alteravatarpartcolor"></a>
### AlterAvatarPartColor

- 参数及类型：
  - idModel:**`number`** Avatar模型ID。
  - ePart:**`number`** Avatar部位编号。
  - aMaskToColors:**`table`** 遮罩1～3的RGB数组，每项为{r,g,b}，通道通常0～1；缺项跳过。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：请求按三个遮罩区域修改 Avatar 部件颜色，贴图可能异步加载；无返回值。 对象或染色绑定不存在时不执行；调用方须保证模型组件及颜色数组有效，本函数不做结构校验。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：idModel, ePart, aMaskToColors
local component = virObj:GetComponent("Model")
if component then
    component:AlterAvatarPartColor(idModel, ePart, aMaskToColors)
end
```

<a id="model-addanchormeshitemwithparam"></a>
### AddAnchorMeshItemWithParam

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
local component = virObj:GetComponent("Model")
if component then
    local result = component:AddAnchorMeshItemWithParam(modelStr, anchorId, partType)
end
```

<a id="model-hasanchormesh"></a>
### HasAnchorMesh

- 参数及类型：
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 枪械或Avatar挂点编号。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 存在至少一个匹配项返回true；参数无效、未找到或缺少对象/组件返回false。
- 该方法的其他说明：检查子部件记录中是否存在指定挂点，不证明当前可见或完成加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：anchorId
local component = virObj:GetComponent("Model")
if component then
    local result = component:HasAnchorMesh(anchorId)
end
```

<a id="model-setskinanchoritemmodel"></a>
### SetSkinAnchorItemModel

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 贴图模型资源串；空字符串恢复原贴图。
- 返回值及类型：未声明。
- 该方法的其他说明：更新已有SKIN挂点贴图部件并请求异步换图，不新增部件；缺少对象或组件时不执行，无返回值，不保证加载成功。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr
local component = virObj:GetComponent("Model")
if component then
    component:SetSkinAnchorItemModel(modelStr)
end
```

<a id="model-getanchormeshidbytype"></a>
### GetAnchorMeshIdByType

- 参数及类型：
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 枪械或Avatar挂点编号。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回首个匹配项从0开始的索引；参数无效、未找到或缺少对象/组件时返回-1。
- 该方法的其他说明：读取首个匹配挂点的底层索引，从0开始；传给本组件大多数子部件修改接口前须加1。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：anchorId
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetAnchorMeshIdByType(anchorId)
end
```

<a id="model-getallanchormeshitem"></a>
### GetAllAnchorMeshItem

- 参数及类型：无
- 返回值及类型：
  - result:**`table`** items 从 1 开始的原生子部件数据列表；没有部件或未取得对象/模型组件时为空表。
- 该方法的其他说明：按当前顺序收集模型组件中的全部原生子部件数据。 数据含 modelStr、boneName、anchorId、partType、position、rotation、scale、visibility、partName 等底层字段；position 未除以 100，不能直接当作 SetAnchorMeshGroup 的场景位置使用。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetAllAnchorMeshItem()
end
```

<a id="model-setneedupdateskineffect"></a>
### SetNeedUpdateSkinEffect

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用皮肤特效更新，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置角色身体的皮肤特效更新开关；依赖对象、模型组件、绑定及身体，不代表立即刷新或同步完成，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = virObj:GetComponent("Model")
if component then
    component:SetNeedUpdateSkinEffect(flag)
end
```

<a id="model-setneedupdaterenderyawoffset"></a>
### SetNeedUpdateRenderYawOffset

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用渲染朝向更新，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置角色身体的渲染朝向偏移更新开关，启用时还将现有主模型局部旋转清零；缺少对象、组件、绑定或身体时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = virObj:GetComponent("Model")
if component then
    component:SetNeedUpdateRenderYawOffset(flag)
end
```

<a id="model-setneedupdatelookup"></a>
### SetNeedUpdateLookUp

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许头部视线更新，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置角色身体的头部视线更新开关；实际执行还受动画能否转头等条件影响，缺少对象、组件、绑定或身体时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = virObj:GetComponent("Model")
if component then
    component:SetNeedUpdateLookUp(flag)
end
```

<a id="model-setvisibility"></a>
### SetVisibility

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏。
  - forceSet:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 强制设置，默认false；同值仍会跳过。
- 返回值及类型：未声明。
- 该方法的其他说明：设置模型可见性；同值时提前返回。非单机路径在编辑器隐藏期间请求显示时只记录状态，组件禁用时底层可能不应用，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, forceSet
local component = virObj:GetComponent("Model")
if component then
    component:SetVisibility(value, forceSet)
end
```

<a id="model-getbonepositionbyname"></a>
### GetBonePositionByName

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 主模型中的真实骨骼名称。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 首个返回值为是否找到骨骼；成功还返回原生世界坐标X/Y/Z，失败时为false,0,0,0。缺少对象、组件、绑定、主模型、骨架或骨骼均视为失败；后3个返回值未单独声明类型槽。
- 该方法的其他说明：查询主模型骨骼的原生世界坐标；需有主模型与蒙皮骨架。本函数不做除100换算，实际共返回成功标志及X/Y/Z三个数值，当前单返回槽仅声明首个标志。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetBonePositionByName(name)
end
```

<a id="model-setsubmeshvisible"></a>
### SetSubMeshVisible

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 角色身体的子网格名称。
  - isshow:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏，默认false。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 存在目标网格时返回身体显示接口结果；名称类型错误、无对象或找不到网格时返回false。
- 该方法的其他说明：先检查角色身体是否存在该子网格，再请求设置其显示状态；不修改子部件组中的visibility。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name, isshow
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetSubMeshVisible(name, isshow)
end
```

<a id="model-setcustommodel"></a>
### SetCustomModel

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用自定义模型，false禁用。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 布尔参数且调用到模型组件时返回true；缺少对象或组件时返回false；参数类型错误时实际返回nil。
- 该方法的其他说明：设置模型组件启用状态，不代表资源已经加载或模型当前可见。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetCustomModel(value)
end
```

<a id="model-setanchormeshcolor"></a>
### SetAnchorMeshColor

- 参数及类型：
  - r:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 红通道，通常0～1。
  - g:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 绿通道，通常0～1。
  - b:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 蓝通道，通常0～1。
  - iMesh:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始，0不表示全部。
  - ePart:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar部位编号。
  - idModel:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 原贴图与遮罩使用的Avatar模型ID。
  - iMask:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 染色遮罩编号：1、2、3。
- 返回值及类型：未声明。
- 该方法的其他说明：请求设置指定子部件的一个遮罩染色区域；参数均须为数字，缺少组件/实体或编号越界时不执行，不保证贴图处理或最终显示完成，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：r, g, b, iMesh, ePart, idModel, iMask
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshColor(r, g, b, iMesh, ePart, idModel, iMask)
end
```

<a id="model-setanchormeshvisiblity"></a>
### SetAnchorMeshVisiblity

- 参数及类型：
  - iMesh:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0表示全部。
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏。
- 返回值及类型：未声明。
- 该方法的其他说明：记录并请求应用指定或全部子部件的可见性；加载期间可延后应用，Avatar项经身体Avatar组件处理，其他项更新绑定物体，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：iMesh, visible
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshVisiblity(iMesh, visible)
end
```

<a id="model-getmodeldata"></a>
### GetModelData

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 返回紧凑JSON字符串；底层无组件数据时为空字符串，缺少对象或模型组件时返回nil。
- 该方法的其他说明：读取包含运行期间已写入修改的模型组件JSON数据，不等待异步加载，也不证明客户端最终显示状态。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetModelData()
end
```

<a id="model-setanchormeshgroup"></a>
### SetAnchorMeshGroup

- 参数及类型：
  - value:**`userdata`** Mini.Array(Mini.CustomData)部件组；位置用场景单位、旋转用度，空数组清空。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：用 Mini.Array(Mini.CustomData) 替换当前子部件组，并重建属性变更监听；无返回值。 校验失败或缺少对象/组件时不执行。普通部件使用 boneName 或 gunAnchorPoint，Avatar 部件使用 avatarAnchorPoint 并请求 Avatar 优先级刷新；资源加载另行完成。 普通部件的非空骨骼名优先，并将输入项的 gunAnchorPoint/avatarAnchorPoint 改为 -1；本接口可能修改传入数组项。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshGroup(value)
end
```

<a id="model-getmodel"></a>
### GetModel

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 返回模型资源串；未取得对象或模型组件时返回 nil。
- 该方法的其他说明：读取当前模型组件记录的资源标识字符串，不等待模型加载完成。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetModel()
end
```

<a id="model-setmodel"></a>
### SetModel

- 参数及类型：
  - value:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 类型_标识形式的模型资源串，如mob_3101或itemprefab_预制ID。
- 返回值及类型：
  - result:**`boolean&#124;nil`** 本声明不开放返回槽。非字符串、缺下划线或解锁检查失败返回false；预制、模板、肤色部件分支返回底层结果，对象/组件数据分支返回布尔值，普通已解锁资源提交后为true；道具/方块及缺少组件等底部路径返回nil。失败前也可能已清理缓存或旧部件。
- 该方法的其他说明：按模型资源串设置对象模型；会清空材质和子部件缓存，模型串改变时先移除旧子部件。资源加载与最终显示另行完成；本声明未开放实际返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetModel(value)
end
```

<a id="model-getcolor"></a>
### GetColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
- 返回值及类型：
  - result:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) 返回小写 0xrrggbb 字符串；索引越界时为 0xffffff，未取得对象或模型组件时为 nil。
- 该方法的其他说明：读取指定材质的 RGB 颜色并转换为十六进制字符串；实际返回字符串，沿用现有 Mini.Color 类型槽。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetColor(index)
end
```

<a id="model-setcolor"></a>
### SetColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - value:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) RGB数值、十六进制串或{r,g,b}，通道0～255，忽略Alpha。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质 RGB 颜色，Alpha 固定为 1；编号 0 或合并子网格模型会设置全部材质。参数错误时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, value
local component = virObj:GetComponent("Model")
if component then
    component:SetColor(index, value)
end
```

<a id="model-getalpha"></a>
### GetAlpha

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回 0～1 的材质不透明度；索引越界时底层返回 0，未取得对象或模型组件时返回 1.0。
- 该方法的其他说明：读取指定材质的不透明度，不等待模型加载；0 全透明，1 完全不透明。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetAlpha(index)
end
```

<a id="model-setalpha"></a>
### SetAlpha

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 不透明度，0透明、1不透明；超范围截断。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质不透明度，底层将数值截断至 0～1；模型加载期间可先记录，最终表现受材质支持情况影响，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, value
local component = virObj:GetComponent("Model")
if component then
    component:SetAlpha(index, value)
end
```

<a id="model-playani"></a>
### PlayAni

- 参数及类型：
  - tag:**`Mini.ModelAction`** 模型动画名称或编号。
  - speed:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 播放速度倍率，1为原速。
  - isLoop:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true循环播放，false单次播放。
- 返回值及类型：
  - result:**`boolean`** 本声明不开放返回槽。参数无效、缺少对象/组件或动画绑定时返回false；其他情况返回底层布尔结果，当前底层提交后为true，不确认动画存在或播放完成。
- 该方法的其他说明：将动画标识转换为字符串后请求角色播放动画；循环参数转换为角色动画循环模式。实际布尔返回值未在本声明中开放，不代表动画已显示。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tag, speed, isLoop
local component = virObj:GetComponent("Model")
if component then
    local result = component:PlayAni(tag, speed, isLoop)
end
```

<a id="model-addanchormeshitemfortrigger"></a>
### AddAnchorMeshItemForTrigger

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 子部件模型资源串，如mob_3101。
  - boneName:**`Mini.SkeletonPoint`** 骨骼挂点名称；为空时使用头部挂点。
  - pos:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 挂点相对位置{x,y,z}，场景单位；省略不设置。
  - scale:**`Mini.Scale`** 各轴缩放{x,y,z}，1为原大小；省略不设置。
  - rotate:**`Mini.Rotation`** 局部欧拉角{x,y,z}，单位度；省略不设置。
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 子部件名称，允许重名；省略时自动命名。
- 返回值及类型：未声明。
- 该方法的其他说明：追加一个子部件并设置模型、挂点及局部变换；非空挂点名交给底层校验，空挂点名改用头部挂点。无返回值，追加成功不代表模型已加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr, boneName, pos, scale, rotate, partName
local component = virObj:GetComponent("Model")
if component then
    component:AddAnchorMeshItemForTrigger(modelStr, boneName, pos, scale, rotate, partName)
end
```

<a id="model-removeanchormeshitembybonename"></a>
### RemoveAnchorMeshItemByBoneName

- 参数及类型：
  - boneName:**`Mini.SkeletonPoint`** 需要删除的骨骼挂点名称。
- 返回值及类型：未声明。
- 该方法的其他说明：删除骨骼挂点名完全匹配的所有子部件，并提交部件变更；无匹配时不删除，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：boneName
local component = virObj:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItemByBoneName(boneName)
end
```

<a id="model-removeanchormeshitembyname"></a>
### RemoveAnchorMeshItemByName

- 参数及类型：
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 需要删除的子部件名称；重名项一起删除。
- 返回值及类型：未声明。
- 该方法的其他说明：删除部件标识完全匹配的所有子部件，并提交部件变更；重名部件会一起删除，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：partName
local component = virObj:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItemByName(partName)
end
```

<a id="model-removeanchormeshitem"></a>
### RemoveAnchorMeshItem

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0删除全部。
- 返回值及类型：未声明。
- 该方法的其他说明：按当前顺序删除子部件；小于等于 0 时删除全部，大于 0 时删除指定编号，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = virObj:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItem(index)
end
```

<a id="model-setanchormeshitemattribute"></a>
### SetAnchorMeshItemAttribute

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0修改全部。
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 子部件模型资源串，如mob_3101。
  - boneName:**`Mini.SkeletonPoint`** 骨骼挂点名称；为空时保留原挂点。
  - pos:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 挂点相对位置{x,y,z}，场景单位；省略保留原值。
  - scale:**`Mini.Scale`** 各轴缩放{x,y,z}，1为原大小；省略保留原值。
  - rotate:**`Mini.Rotation`** 局部欧拉角{x,y,z}，单位度；省略保留原值。
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 子部件名称，允许重名；省略保留原名。
- 返回值及类型：未声明。
- 该方法的其他说明：修改已有子部件的模型、名称与局部变换；编号小于等于 0 时遍历全部。非空骨骼名提交底层校验，空值保留原挂点；不新增部件，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, modelStr, boneName, pos, scale, rotate, partName
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshItemAttribute(index, modelStr, boneName, pos, scale, rotate, partName)
end
```

<a id="model-setsubmodelvisible"></a>
### SetSubModelVisible

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 当前模型中的子模型名称。
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示、false隐藏；兼容字符串true/false。
- 返回值及类型：
  - result:**`boolean`** 本声明不开放返回槽。参数有效且调用到模型组件时返回true，仅表示已提交；参数类型错误或缺少对象/组件时返回false，不验证子模型名称是否存在。
- 该方法的其他说明：记录指定子模型名称的可见性并请求更新，主模型加载期间延后应用；实际布尔返回值未在本声明中开放，true 仅表示已提交给模型组件。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name, visible
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetSubModelVisible(name, visible)
end
```

<a id="model-setmatvector2f"></a>
### SetMatVector2f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始，0表示全部。
  - key:**`string`** 着色器二维向量属性名。
  - valueTable:**`table`** 二维向量{x,y}，单位由着色器属性定义。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：设置材质着色器的2维向量属性；无返回值，底层布尔结果不向上传递。 需先等待 IsMatInited() 为 true；模型加载期间底层拒绝设置。编号 0 或合并子网格模型会设置全部材质，参数错误或缺少对象/组件时不执行。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatVector2f(index, key, valueTable)
end
```

<a id="model-setmatvector3f"></a>
### SetMatVector3f

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器三维向量属性名。
  - valueTable:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 三维向量{x,y,z}，单位由着色器属性定义。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器三维向量，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatVector3f(index, key, valueTable)
end
```

<a id="model-setmatvector4f"></a>
### SetMatVector4f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始，0表示全部。
  - key:**`string`** 着色器四维向量属性名。
  - valueTable:**`table`** 四维向量{x,y,z,w}，单位由着色器属性定义。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：设置材质着色器的4维向量属性；无返回值，底层布尔结果不向上传递。 需先等待 IsMatInited() 为 true；模型加载期间底层拒绝设置。编号 0 或合并子网格模型会设置全部材质，参数错误或缺少对象/组件时不执行。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatVector4f(index, key, valueTable)
end
```

<a id="model-setmatcolor"></a>
### SetMatColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器颜色属性名。
  - valueTable:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) RGBA颜色表{r,g,b,a}，四通道必填，通常0～255。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器RGBA颜色，需先等待IsMatInited()为true；加载期间底层拒绝设置。参数类型错误或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatColor(index, key, valueTable)
end
```

<a id="model-setmatfloat"></a>
### SetMatFloat

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器数值属性名。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 属性数值，单位和范围由着色器定义。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器数值属性，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = virObj:GetComponent("Model")
if component then
    component:SetMatFloat(index, key, value)
end
```

<a id="model-setmatbool"></a>
### SetMatBool

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器关键字名称。
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用关键字，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器布尔关键字，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = virObj:GetComponent("Model")
if component then
    component:SetMatBool(index, key, value)
end
```

<a id="model-setmattexture"></a>
### SetMatTexture

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 非空的着色器贴图属性名。
  - value:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 贴图标识：8_云资源两段ID、0_内置UI资源ID或本地资源路径。
- 返回值及类型：未声明。
- 该方法的其他说明：请求设置和加载材质贴图，需先等待IsMatInited()为true；参数错误、名称/资源为空、仍在加载或缺少对象/组件时不执行，不保证异步加载成功，底层返回值不向上传递。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = virObj:GetComponent("Model")
if component then
    component:SetMatTexture(index, key, value)
end
```

<a id="model-getmatcolor"></a>
### GetMatColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器颜色属性名。
- 返回值及类型：
  - result:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) 返回含r/g/b/a的表，底层归一化通道各乘255，不取整；编号越界或未找到属性时四通道均为255。参数类型错误或缺少对象/组件时返回nil。
- 该方法的其他说明：先读组件记录的颜色属性，客户端可回退读取材质；实际返回普通Lua表{r,g,b,a}，使用Mini.Color描述同形颜色数据，不构造Mini.Color实例。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatColor(index, key)
end
```

<a id="model-getmatfloat"></a>
### GetMatFloat

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器数值属性名。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回记录或材质中的数值；编号越界或未找到属性时为1.0，参数类型错误或缺少对象/组件时返回nil。
- 该方法的其他说明：先读组件记录的数值属性，客户端可回退读取材质。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatFloat(index, key)
end
```

<a id="model-getmatbool"></a>
### GetMatBool

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器关键字名称。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回关键字状态；编号越界、关键字不存在或未启用时为false，参数类型错误或缺少对象/组件时为nil。
- 该方法的其他说明：先读组件记录的布尔关键字，客户端可回退读取材质。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatBool(index, key)
end
```

<a id="model-getmatvector2f"></a>
### GetMatVector2f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始。
  - key:**`string`** 着色器二维向量属性名。
- 返回值及类型：
  - result:**`table&#124;nil`** value 含 x/y 数值字段的表，返回原始分量；编号越界或未找到属性时为零向量，参数类型错误或缺少对象/组件时为 nil。
- 该方法的其他说明：读取材质着色器的2维向量属性；先读组件记录，客户端可回退读取材质。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatVector2f(index, key)
end
```

<a id="model-getmatvector3f"></a>
### GetMatVector3f

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器三维向量属性名。
- 返回值及类型：
  - result:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 返回含x/y/z的原始数值表；编号越界或未找到属性时各分量均为0，参数类型错误或缺少对象/组件时为nil。
- 该方法的其他说明：先读组件记录的三维向量，客户端可回退读取材质；实际返回普通Lua表{x,y,z}，Mini.Vec3只描述同形数据，不执行坐标换算。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatVector3f(index, key)
end
```

<a id="model-getmatvector4f"></a>
### GetMatVector4f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始。
  - key:**`string`** 着色器四维向量属性名。
- 返回值及类型：
  - result:**`table&#124;nil`** value 含 x/y/z/w 数值字段的表，返回原始分量；编号越界或未找到属性时为零向量，参数类型错误或缺少对象/组件时为 nil。
- 该方法的其他说明：读取材质着色器的4维向量属性；先读组件记录，客户端可回退读取材质。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatVector4f(index, key)
end
```

<a id="model-ismatinited"></a>
### IsMatInited

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 底层不再等待模型加载时返回true；仍在等待或缺少对象/组件时返回false。
- 该方法的其他说明：查询模型组件是否结束等待模型加载阶段，可作SetMat系列前置条件；不证明所有异步贴图或最终画面已完成。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:IsMatInited()
end
```

<a id="component-tag"></a>
## 标签组件接口 `Tag`

为对象添加标签能力，可添加、删除、查询和同步标签。

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [AddTag(...)](#tag-addtag) | 添加标签 |
| 2 | [DeleteTag(...)](#tag-deletetag) | 删除标签 |
| 3 | [ClearTag(...)](#tag-cleartag) | 清空标签 |
| 4 | [HasTag(...)](#tag-hastag) | 查找标签 |
| 5 | [GetTag(...)](#tag-gettag) | 获取标签 |

<a id="tag-addtag"></a>
### AddTag

- 参数及类型：
  - tags:**`Mini.Tag`** 标签字符串或数组；仅含字母、数字、下划线和点。
  - icount:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 引用计数，默认1；小于等于0按1处理。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 至少一个字符串标签被底层添加时返回true（包含已有标签计数增加）；方块对象、无组件、标签无法转换或没有可添加项时返回false。
- 该方法的其他说明：给非方块对象添加一个或多个标签的引用计数，已有同名标签则累加；首次访问可能创建底层标签组件。仅处理不含非法字符的字符串，部分成功即返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, icount
local component = virObj:GetComponent("Tag")
if component then
    local result = component:AddTag(tags, icount)
end
```

<a id="tag-deletetag"></a>
### DeleteTag

- 参数及类型：
  - tags:**`Mini.Tag`** 要删除的标签字符串或数组。
  - icount:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 删除的引用计数，默认0；小于等于0完整删除。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 至少一个指定标签存在且被底层处理时为true，不代表所有标签都存在或均已完全移除；方块、无组件、输入无法转换或全未命中时为false。
- 该方法的其他说明：从非方块对象删除一个或多个标签的引用计数；计数减至0时移除标签。首次访问可能创建底层标签组件，任一标签存在并被处理即返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, icount
local component = virObj:GetComponent("Tag")
if component then
    local result = component:DeleteTag(tags, icount)
end
```

<a id="tag-cleartag"></a>
### ClearTag

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 底层标签组件存在并调用Clear后返回nil；方块对象或组件不可用时返回false。现有Mini.Bool声明保留，实际成功分支不是true。
- 该方法的其他说明：清空非方块对象的所有标签及引用计数；首次访问可能创建底层标签组件。当前成功分支调用void接口，不返回成功布尔值。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Tag")
if component then
    local result = component:ClearTag()
end
```

<a id="tag-hastag"></a>
### HasTag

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
local component = virObj:GetComponent("Tag")
if component then
    local result = component:HasTag(tags, mathcmode, bexactmatch)
end
```

<a id="tag-gettag"></a>
### GetTag

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Array`**（元素类型：**`Mini.Tag`**） 非方块有标签时返回字符串数组table，顺序未保证；无标签或无组件时返回nil。方块预制编辑对象返回nil，其他方块转发Service.Item:GetTags的数组或nil。
- 该方法的其他说明：获取标签名称列表，不返回引用计数；非方块首次访问可能创建标签组件，运行时方块返回道具配置标签。脚本可读取返回列表，当前触发器尚未支持此标签数组返回槽。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Tag")
if component then
    local result = component:GetTag()
end
```

<a id="component-chest"></a>
## Chest组件接口 `Chest`

为方块添加箱子能力，可配置存储和打开交互。

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [OpenBox(...)](#chest-openbox) | 打开储物箱 |
| 2 | [CloseBox(...)](#chest-closebox) | 关闭储物箱 |
| 3 | [ClearBox(...)](#chest-clearbox) | 清空储物箱 |
| 4 | [SpawnItem(...)](#chest-spawnitem) | 生成物品 |
| 5 | [RemoveItem(...)](#chest-removeitem) | 移除物品 |
| 6 | [PutItem(...)](#chest-putitem) | 放入物品 |
| 7 | [TakeItem(...)](#chest-takeitem) | 取出物品 |
| 8 | [GetGridCount(...)](#chest-getgridcount) | 获取格子数量 |
| 9 | [GetUsedGridCount(...)](#chest-getusedgridcount) | 已使用格子数量 |
| 10 | [GetFreeGridCount(...)](#chest-getfreegridcount) | 剩余空格数量 |

<a id="chest-openbox"></a>
### OpenBox

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
- 返回值及类型：
  - result:**`boolean&#124;nil`** 开箱请求成功返回 true；位置缺失、玩家 ID 无效或下游开箱失败为 false；编辑模式为 nil。现有元数据未声明返回槽。
- 该方法的其他说明：按玩家和方块坐标请求打开储物箱；位置各轴向下取整，不读取 pos.worldId/mapId，返回值不确认客户端界面最终显示。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId
local component = virObj:GetComponent("Chest")
if component then
    local result = component:OpenBox(pos, playerId)
end
```

<a id="chest-closebox"></a>
### CloseBox

- 参数及类型：
  - pos:**`any`** 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
- 返回值及类型：
  - result:**`boolean&#124;nil`** 找到玩家且调用 closeContainerAndNotifyUI 后为 true；玩家 ID 无效、玩家或方法不存在为 false；编辑模式为 nil，不等待客户端关闭完成。
- 该方法的其他说明：关闭指定玩家当前打开的容器并通知界面，pos 只是触发器注入占位，不要求玩家打开的是该位置箱子。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId
local component = virObj:GetComponent("Chest")
if component then
    local result = component:CloseBox(pos, playerId)
end
```

<a id="chest-clearbox"></a>
### ClearBox

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:**`boolean&#124;nil`** 找到容器并执行 clear 后为 true；位置无效、世界或容器不存在等失败为 false；编辑模式为 nil。
- 该方法的其他说明：清空目标位置储物箱；坐标向下取整，世界按 pos.worldId、pos.mapId、组件对象世界、当前主机世界依次回退。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = virObj:GetComponent("Chest")
if component then
    local result = component:ClearBox(pos)
end
```

<a id="chest-spawnitem"></a>
### SpawnItem

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 生成数量，大于0。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 正常下游调用返回实际加入数量（可能为 0）；位置/数量检查失败或道具禁止脚本使用为 false；资源转换失败、世界/容器不存在或编辑模式等情况为 nil。
- 该方法的其他说明：向目标位置储物箱凭空加入道具，不扣除任何玩家背包；请求数量须大于 0，实际加入量受容器容量等条件限制。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, itemType, count
local component = virObj:GetComponent("Chest")
if component then
    local result = component:SpawnItem(pos, itemType, count)
end
```

<a id="chest-removeitem"></a>
### RemoveItem

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 移除数量，大于0。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 实际 Lua 返回 boolean：找到容器并调用移除为 true，位置/数量/资源/世界/容器无效等为 false；编辑模式为 nil。返回槽表达执行标志，true 不表示移除了请求数量。
- 该方法的其他说明：从目标位置储物箱按道具类型移除请求数量；本函数实际透传下游执行标志，不返回实际移除数量。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, itemType, count
local component = virObj:GetComponent("Chest")
if component then
    local result = component:RemoveItem(pos, itemType, count)
end
```

<a id="chest-putitem"></a>
### PutItem

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 放入数量，大于0，受持有量和箱子容量限制。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回实际入箱数量（正数）；位置/参数/资源检查失败、无持有量或未实际入箱时为 false；编辑模式为 nil。数量不代表玩家背包实际扣除已核验。
- 该方法的其他说明：先向目标储物箱加入玩家持有的道具，再请求从玩家背包扣除实际入箱数量；未检查扣除结果，不保证完整转移成功。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId, itemType, count
local component = virObj:GetComponent("Chest")
if component then
    local result = component:PutItem(pos, playerId, itemType, count)
end
```

<a id="chest-takeitem"></a>
### TakeItem

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
  - playerId:**`Mini.Player`** 玩家ID，可传数值字符串。
  - itemType:[**`Mini.Item`**](../introduction/componentattr.md#mini-item) 道具配置ID或自定义资源AssetId。
  - count:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 取出数量，大于0，受存量和背包空间限制。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回实际加入玩家背包的数量（正数）；位置/参数/资源检查失败、无空间/存量或未实际加入时为 false；编辑模式为 nil。数量不代表箱内实际扣除已核验。
- 该方法的其他说明：按请求量、背包剩余容量和箱内存量的最小值尝试给玩家道具，再请求从箱内扣除实际给出量；未检查箱内扣除结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos, playerId, itemType, count
local component = virObj:GetComponent("Chest")
if component then
    local result = component:TakeItem(pos, playerId, itemType, count)
end
```

<a id="chest-getgridcount"></a>
### GetGridCount

- 参数及类型：
  - pos:**`any`** 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 原样返回 maxgridcount；预设枚举为 5、10、30、60。没有额外的容器存在性检查。
- 该方法的其他说明：读取类型级 maxgridcount 属性，不按 pos 查询实际容器；pos 是触发器注入占位且被忽略。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = virObj:GetComponent("Chest")
if component then
    local result = component:GetGridCount(pos)
end
```

<a id="chest-getusedgridcount"></a>
### GetUsedGridCount

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回扫描范围内道具 ID 非 0 且数量大于 0 的格子数；位置无效或首格查询失败为 0，不区分空箱与查询失败。
- 该方法的其他说明：按目标位置查询被道具占用的格子数量；最多扫描第1～200格，遇到首个无效格子或查询失败即停止。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = virObj:GetComponent("Chest")
if component then
    local result = component:GetUsedGridCount(pos)
end
```

<a id="chest-getfreegridcount"></a>
### GetFreeGridCount

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回扫描范围内剩余空格数；位置无效或首格查询失败为 0，不区分满箱与查询失败。
- 该方法的其他说明：按扫描得到的总格数减去已占用格数计算空格，最小为 0；最多扫描第1～200格，首个无效格子或查询失败时停止。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = virObj:GetComponent("Chest")
if component then
    local result = component:GetFreeGridCount(pos)
end
```

<a id="component-summonmobblock"></a>
## 召唤生物方块组件接口 `SummonMobBlock`

<a id="summonmobblock-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `mobType` | [**`Mini.MobType`**](../introduction/componentattr.md#mini-mobtype) | 只读 | `3400` | 召唤生物；召唤时使用的生物预制类型，供开发者只读查询；召唤方块被移除后才尝试创建生物。 |
| `detectRange` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 只读 | `3` | 检测范围(格)；自动召唤检测玩家的逐轴距离上限（格），形成方块坐标附近的立方体范围；主动交互或SummonAt忽略此范围，只读。；配置范围：1～64 |
| `summonProbability` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 只读 | `50` | 召唤概率；每次自动检测到范围内玩家时召唤的百分比概率，0不自动召唤、100必定尝试；主动交互或SummonAt忽略此概率，只读。；配置范围：0～100 |
| `checkInterval` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 只读 | `1` | 检测间隔(s)；自动召唤检测间隔（秒），由方块tick累计时间控制；主动交互或SummonAt不受该间隔限制，只读。；配置范围：0.2～30 |

属性访问示例：

```lua
local component = virObj:GetComponent("SummonMobBlock")
if component then
    local currentValue = component.mobType
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SummonAt(...)](#summonmobblock-summonat) | 召唤生物 |

<a id="summonmobblock-summonat"></a>
### SummonAt

- 参数及类型：
  - pos:**`table&#124;userdata`** 方块坐标（触发器自动传入，脚本调用时需提供）。
- 返回值及类型：
  - result:**`Mini.Mob`** 创建列表首项作为新生物对象 ID 返回；编辑模式、位置格式不符/缺坐标、无地图、原位置为空或创建未返回对象时为 nil。取整后 y<=0 时创建路径拒绝生物，但原方块已被删除。
- 该方法的其他说明：在目标方块位置强制召唤 mobType 指定的生物，忽略检测范围与概率；先播放特效、删除原方块，再尝试创建生物。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：pos
local component = virObj:GetComponent("SummonMobBlock")
if component then
    local result = component:SummonAt(pos)
end
```
