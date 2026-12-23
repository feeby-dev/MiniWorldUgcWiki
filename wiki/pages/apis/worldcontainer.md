> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/worldcontainer.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="容器模块管理接口-worldcontainer"></a>
# 容器模块管理接口 `WorldContainer`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [CheckStorage(...)](#checkstorage) | 检测储物箱 |
| 2 | [ClearStorageBox(...)](#clearstoragebox) | 清空储物箱 |
| 3 | [CheckStorageEmptyGrid(...)](#checkstorageemptygrid) | 检测储物箱空位 |
| 4 | [SetStorageItem(...)](#setstorageitem) | 设置储物箱格子道具 |
| 5 | [GetStorageItem(...)](#getstorageitem) | 获取储物箱格子道具 |
| 6 | [AddStorageItem(...)](#addstorageitem) | 储物箱添加道具 |
| 7 | [RemoveStorageItemByID(...)](#removestorageitembyid) | 储物箱按类型移除道具 |
| 8 | [RemoveStorageItemByIndex(...)](#removestorageitembyindex) | 储物箱按格子移除道具 |
| 9 | [AddItemToContainer(...)](#additemtocontainer) | 储物箱添加道具(大箱) |
| 10 | [RemoveContainerItemByID(...)](#removecontaineritembyid) | 移除储物箱中一定数量道具 |
| 11 | [ClearContainer(...)](#clearcontainer) | 清空容器 |
| 12 | [AddWorldStorageItems(...)](#addworldstorageitems) | 批量添加储物箱道具 |
| 13 | [GetStorageItemInstanceId(...)](#getstorageiteminstanceid) | 获取储物箱道具实例ID |
| 14 | [GetAllStorageItemInstanceIds(...)](#getallstorageiteminstanceids) | 获取储物箱全部道具实例ID |
| 15 | [SwapContainerItem(...)](#swapcontaineritem) | 交换容器与背包道具 |
| 16 | [GetGridAttr(...)](#getgridattr) | 获取格子属性 |

<a id="checkstorage"></a>
## CheckStorage

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型： ret:boolean,resIdOrBlockId:number|nil:是否为储物箱及方块标识（否仅返回false）
- 该方法的其他说明： 检测指定坐标是否为储物箱或 MOD 容器；是则返回方块资源ID或配置ID
- 具体使用案例如下：

```lua
    local isStorage = WorldContainer:CheckStorage(x, y, z, worldId)
```

<a id="clearstoragebox"></a>
## ClearStorageBox

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否清空成功
- 该方法的其他说明： 清空指定坐标储物箱内所有物品
- 具体使用案例如下：

```lua
        apiSuccess = WorldContainer:ClearStorageBox(x, y, z, worldId)
```

<a id="checkstorageemptygrid"></a>
## CheckStorageEmptyGrid

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型ID或资源ID
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否有可用格子
- 该方法的其他说明： 检测储物箱是否还有空位或可叠加存放指定道具
- 具体使用案例如下：

```lua
    local isEmpty = WorldContainer:CheckStorageEmptyGrid(x, y, z, 100, worldId)
```

<a id="setstorageitem"></a>
## SetStorageItem

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - offset:[**`number`**](global.md#lua_type) 格子索引(从1开始)
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型ID或资源ID
  - num:[**`number`**](global.md#lua_type) 数量
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 按格子索引直接设置储物箱内道具与数量
- 具体使用案例如下：

```lua
        apiSuccess = WorldContainer:SetStorageItem(x, y, z, 3, 12500, 10, worldId)
```

<a id="getstorageitem"></a>
## GetStorageItem

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - offset:[**`number`**](global.md#lua_type) 格子索引(从1开始)
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型： ret:itemid:number|string|nil,num:number|nil:道具ID与数量（失败返回nil）
- 该方法的其他说明： 读取储物箱指定格子的道具ID与数量
- 具体使用案例如下：

```lua
    local itemId, num = WorldContainer:GetStorageItem(x, y, z, 1, worldId)
```

<a id="addstorageitem"></a>
## AddStorageItem

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型ID或资源ID
  - num:[**`number`**](global.md#lua_type) 数量
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) / [**`boolean`**](global.md#lua_type) / nil 实际添加数量（锁定商品返回false，失败返回nil）
- 该方法的其他说明： 向储物箱按堆叠规则添加道具，返回实际加入的数量
- 具体使用案例如下：

```lua
        addNum = WorldContainer:AddStorageItem(x, y, z, 12507, 10, worldId)
```

<a id="removestorageitembyid"></a>
## RemoveStorageItemByID

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型ID或资源ID
  - num:[**`number`**](global.md#lua_type) / nil 移除数量
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否执行成功
- 该方法的其他说明： 从储物箱中按道具类型移除指定数量（num 缺省或极大时表示尽量清空该类型）
- 具体使用案例如下：

```lua
    local isSuccess = WorldContainer:RemoveStorageItemByID(x, y, z, 12507, 3, worldId)
```

<a id="removestorageitembyindex"></a>
## RemoveStorageItemByIndex

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - offset:[**`number`**](global.md#lua_type) 格子索引(从1开始)
  - num:[**`number`**](global.md#lua_type) / nil 移除数量
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否移除成功
- 该方法的其他说明： 从储物箱指定格子移除一定数量道具
- 具体使用案例如下：

```lua
    local isSuccess = WorldContainer:RemoveStorageItemByIndex(x, y, z, 1, 5, worldId)
```

<a id="additemtocontainer"></a>
## AddItemToContainer

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型ID或资源ID
  - num:[**`number`**](global.md#lua_type) 数量
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) / [**`boolean`**](global.md#lua_type) 实际添加数量（失败返回false）
- 该方法的其他说明： 向储物箱添加道具；成功返回本次实际加入数量
- 具体使用案例如下：

```lua
        addNum = WorldContainer:AddItemToContainer(x, y, z, 12500, 10, worldId)
```

<a id="removecontaineritembyid"></a>
## RemoveContainerItemByID

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型ID或资源ID
  - num:[**`number`**](global.md#lua_type) 数量
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否移除成功
- 该方法的其他说明： 移除储物箱中一定数量道具
- 具体使用案例如下：

```lua
        isSuccess = WorldContainer:RemoveContainerItemByID(x, y, z, 12500, 5, worldId)
```

<a id="clearcontainer"></a>
## ClearContainer

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否清空成功
- 该方法的其他说明： 清空指定坐标上通用容器内所有物品
- 具体使用案例如下：

```lua
        apiSuccess = WorldContainer:ClearContainer(x, y, z, worldId)
```

<a id="addworldstorageitems"></a>
## AddWorldStorageItems

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - itemids:[**`table`**](global.md#lua_type) 道具列表({itemId,itemNum}...)
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) 累计成功添加数量
- 该方法的其他说明： 批量向储物箱添加多组道具（每项含 itemId、itemNum），返回累计成功添加的总数量
- 具体使用案例如下：

```lua
        addNum = WorldContainer:AddWorldStorageItems(x, y, z, {{itemId = 12541, itemNum = 10}}, worldId)
```

<a id="getstorageiteminstanceid"></a>
## GetStorageItemInstanceId

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - offset:[**`number`**](global.md#lua_type) 格子索引(从1开始)
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`string`**](global.md#lua_type) / nil 实例ID（无则返回nil）
- 该方法的其他说明： 读取储物箱某格道具的实例ID字符串（仅当格子含实例数据时有效）
- 具体使用案例如下：

```lua
    local result = WorldContainer:GetStorageItemInstanceId(x, y, z, 1, worldId)
```

<a id="getallstorageiteminstanceids"></a>
## GetAllStorageItemInstanceIds

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - worldId:[**`number`**](global.md#lua_type) / nil 星球ID(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`table`**](global.md#lua_type) / nil 实例ID字符串数组（失败返回nil）
- 该方法的其他说明： 枚举储物箱内所有带实例ID的格子，收集实例ID列表（仅含通过接口创建的实例道具）
- 具体使用案例如下：

```lua
    local result = WorldContainer:GetAllStorageItemInstanceIds(x, y, z, worldId)
```

<a id="swapcontaineritem"></a>
## SwapContainerItem

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - grid:[**`number`**](global.md#lua_type) 容器格子索引(从1开始，熔炉为约定槽位)
  - uin:[**`number`**](global.md#lua_type) 玩家objid
  - grid2:[**`number`**](global.md#lua_type) 背包格子索引(从1开始)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) / nil 是否成功（坐标无方块等可能返回nil）
- 该方法的其他说明： 在玩家背包与指定坐标的储物箱或熔炉之间移动或交换道具
- 具体使用案例如下：

```lua
    local ret = WorldContainer:SwapContainerItem(x, y, z, 1, uin, BackpackBeginIndex.Shortcut)
```

<a id="getgridattr"></a>
## GetGridAttr

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 坐标x
  - y:[**`number`**](global.md#lua_type) 坐标y
  - z:[**`number`**](global.md#lua_type) 坐标z
  - gridid:number:格子ID,attr:number:属性枚举(GridAttr)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) 属性值
- 该方法的其他说明： 获取格子属性
- 具体使用案例如下：

```lua
	local num = WorldContainer:GetGridAttr(x, y, z, 1, GridAttr.ItemNum)
```
