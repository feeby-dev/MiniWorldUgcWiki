> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/area.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="区域模块管理接口-area"></a>
# 区域模块管理接口 `Area`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [CreateAreaPrefab(...)](#createareaprefab) | 创建区域对象 |
| 2 | [GetAreaUuidByObjId(...)](#getareauuidbyobjid) | 通过区域对象ID获取区域uuid |
| 3 | [CreateAreaRectByRange(...)](#createarearectbyrange) | 创建矩形区域 |
| 4 | [DestroyArea(...)](#destroyarea) | 销毁区域 |
| 5 | [GetAreaCenter(...)](#getareacenter) | 获取区域中间点 |
| 6 | [GetAreaRectLength(...)](#getarearectlength) | 获取区域各边长 |
| 7 | [GetAreaRectRange(...)](#getarearectrange) | 获取区域范围 |
| 8 | [GetRandomPos(...)](#getrandompos) | 随机区域内位置 |
| 9 | [ObjInArea(...)](#objinarea) | 检测对象是否在区域内 |
| 10 | [BlockInArea(...)](#blockinarea) | 检测区域内是否有某个方块 |
| 11 | [PosInArea(...)](#posinarea) | 位置是否在区域内 |
| 12 | [GetAreaPlayers(...)](#getareaplayers) | 获取区域中的所有玩家 |
| 13 | [GetAreaCreatures(...)](#getareacreatures) | 获取区域中的所有生物 |
| 14 | [ClearAllBlock(...)](#clearallblock) | 清空区域内全部方块 |
| 15 | [CloneAreaBlock(...)](#cloneareablock) | 复制区域内方块到另一个区域 |
| 16 | [ReplaceAreaBlock(...)](#replaceareablock) | 替换方块类型为新的方块类型 |
| 17 | [GetAllObjsInAreaRange(...)](#getallobjsinarearange) | 获取区域范围内全部对象 |
| 18 | [GetAllPlayersInAreaRange(...)](#getallplayersinarearange) | 获取区域范围内全部玩家 |
| 19 | [GetAllCreaturesInAreaRange(...)](#getallcreaturesinarearange) | 获取区域范围内全部生物 |
| 20 | [FillBlockAreaRange(...)](#fillblockarearange) | 用方块填充区域范围 |
| 21 | [ClearAllBlockAreaRange(...)](#clearallblockarearange) | 清空区域范围内方块 |
| 22 | [DestroyAllBlock(...)](#destroyallblock) | 破坏区域内的方块 |
| 23 | [CloneAreaRange(...)](#clonearearange) | 复制区域范围内方块到另一个区域 |
| 24 | [ReplaceAreaRangeBlock(...)](#replacearearangeblock) | 替换区域范围方块 |
| 25 | [GetRandomAirPos(...)](#getrandomairpos) | 获取一个区域内随机空气方块 |
| 26 | [GetAreaBlockTypes(...)](#getareablocktypes) | 获取区域内的方块类型 |
| 27 | [GetBlockNum(...)](#getblocknum) | 获取区域内的方块数量 |
| 28 | [CheckRangeCanPlace(...)](#checkrangecanplace) | 检查指定范围内是否可以放置方块 |
| 29 | [GetRelativeActors(...)](#getrelativeactors) | 获取区域中指定玩家关系的角色 |

<a id="createareaprefab"></a>
## CreateAreaPrefab

- 参数及类型：
  - pos:[**`table`**](global.md#lua_type) 区域底部中心位置
  - size:[**`table`**](global.md#lua_type) 区域大小
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - obj:[**`table`**](global.md#lua_type) 区域对象
  - id:[**`number`**](global.md#lua_type) 区域对象ID
- 该方法的其他说明： 创建区域预制体对象，设置区域大小和位置，返回区域对象和对象ID
- 具体使用案例如下：

```lua
    -- 在玩家位置下方上创建一个20*20*20 尺寸的区域对象， 玩家在整个区域包围盒底面正中心

    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    --区域对象也是对象，可以挂载组件等

    if area then

        local areaId = area:GetId() -- 获取区域对象的id

    end

    local startPos, endPos = Area:GetAreaRectRange(area:GetId())
```

<a id="getareauuidbyobjid"></a>
## GetAreaUuidByObjId

- 参数及类型：
  - objId:[**`number`**](global.md#lua_type) 区域对象ID
- 返回值及类型：
  - id:[**`number`**](global.md#lua_type) 区域uuid
- 该方法的其他说明： 根据区域对象ID获取对应的区域唯一标识符(uuid)
- 具体使用案例如下：

```lua
    local area, areaId = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 1, y = 1, z = 1}, worldId)

    local result = Area:GetAreaUuidByObjId(areaId)
```

<a id="createarearectbyrange"></a>
## CreateAreaRectByRange

- 参数及类型：
  - posBeg:[**`table`**](global.md#lua_type) 区域起始坐标
  - posEnd:[**`table`**](global.md#lua_type) 区域结束坐标
  - btmp:[**`boolean`**](global.md#lua_type) 是否是临时区域
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - id:[**`number`**](global.md#lua_type) 区域ID
- 该方法的其他说明： 根据起始和结束坐标创建矩形区域，通过范围定义区域边界
- 具体使用案例如下：

```lua
    -- 以玩家为底面中心位置 创建一个矩形区域，指定起始点和终点

    local startPos = {x = x - 10, y = y , z = z - 10}

    local endPos = {x = x + 10, y = y + 20, z = z + 10}

    local areaId = Area:CreateAreaRectByRange(startPos, endPos, false, worldId)
```

<a id="destroyarea"></a>
## DestroyArea

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 销毁指定ID的区域，释放区域资源
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    -- 销毁区域

    local result = Area:DestroyArea(area:GetId())
```

<a id="getareacenter"></a>
## GetAreaCenter

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
- 返回值及类型：
  - pos:[**`table`**](global.md#lua_type) 区域中心位置
- 该方法的其他说明： 获取指定区域的中心点坐标位置
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    -- 获取区域中心点

    local centerPos = Area:GetAreaCenter(area:GetId())
```

<a id="getarearectlength"></a>
## GetAreaRectLength

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
- 返回值及类型：
  - lenx:[**`number`**](global.md#lua_type) x轴向长度
  - leny:[**`number`**](global.md#lua_type) y轴向长度
  - lenz:[**`number`**](global.md#lua_type) z轴向长度
- 该方法的其他说明： 获取指定区域在三个轴向上的长度尺寸
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    -- 获取矩形区域的长度

    local lengthX, lengthY, lengthZ = Area:GetAreaRectLength(area:GetId())
```

<a id="getarearectrange"></a>
## GetAreaRectRange

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
- 返回值及类型：
  - posBeg:[**`table`**](global.md#lua_type) 区域起始坐标
  - posEnd:[**`table`**](global.md#lua_type) 区域结束坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id
- 该方法的其他说明： 获取指定区域的边界范围，返回起始坐标、结束坐标和所在星球ID
- 具体使用案例如下：

```lua
    -- 获取矩形区域的范围

    local startPos, endPos = Area:GetAreaRectRange(area:GetId())
```

<a id="getrandompos"></a>
## GetRandomPos

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
- 返回值及类型：
  - pos:[**`table`**](global.md#lua_type) 随机坐标
- 该方法的其他说明： 在指定区域内随机获取一个坐标位置
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    -- 获取区域内随机位置

    local pos = Area:GetRandomPos(area:GetId())
```

<a id="objinarea"></a>
## ObjInArea

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
  - objid:[**`number`**](global.md#lua_type) 对象ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否在区域内
- 该方法的其他说明： 检测指定对象是否位于指定区域内
- 具体使用案例如下：

```lua
    -- 检查对象是否在区域内

    local result = Area:ObjInArea(area:GetId(), playerId)
```

<a id="blockinarea"></a>
## BlockInArea

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否在区域内
- 该方法的其他说明： 检测指定区域内是否存在指定类型的方块
- 具体使用案例如下：

```lua
    -- 检查指定位置的方块是否在区域内

    local isInArea = Area:BlockInArea(area:GetId(), 200)
```

<a id="posinarea"></a>
## PosInArea

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域唯一ID
  - pos:[**`table`**](global.md#lua_type) 位置(x|y|z)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否在区域内
- 该方法的其他说明： 检测指定位置坐标是否位于指定区域内
- 具体使用案例如下：

```lua
    -- 检查位置是否在区域内

    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    local result = Area:PosInArea(area:GetId(), {x = x, y = y, z = z}, worldId)
```

<a id="getareaplayers"></a>
## GetAreaPlayers

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域唯一ID
- 返回值及类型：
  - objids:[**`table`**](global.md#lua_type) 玩家ID组
- 该方法的其他说明： 获取指定区域内的所有玩家对象ID列表
- 具体使用案例如下：

```lua
    -- 获取区域内所有玩家

    local players = Area:GetAreaPlayers(area:GetId())
```

<a id="getareacreatures"></a>
## GetAreaCreatures

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域唯一ID
- 返回值及类型：
  - objids:[**`table`**](global.md#lua_type) 生物ID组
- 该方法的其他说明： 获取指定区域内的所有生物对象ID列表，注意当帧创建的生物无法获取
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    -- 获取区域内的所有生物

    local creatures = Area:GetAreaCreatures(area:GetId())
```

<a id="clearallblock"></a>
## ClearAllBlock

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域唯一ID
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
  - num:[**`number`**](global.md#lua_type) 最大清除数量
  - btriggerevent:[**`boolean`**](global.md#lua_type) 是否触发事件(默认false)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 清空指定区域内的所有方块，可指定方块类型和最大清除数量，支持触发事件
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    -- 清除区域内的所有201方块

    local result = Area:ClearAllBlock(area:GetId(), 201)
```

<a id="cloneareablock"></a>
## CloneAreaBlock

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域唯一ID
  - pos:[**`table`**](global.md#lua_type) 目标起始位置
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 将指定区域内的方块复制到目标位置的另一个区域
- 具体使用案例如下：

```lua
    -- 克隆区域内的方块

    local isSuccess = Area:CloneAreaBlock(cAreaId, {x = x + 10, y = y, z = z - 10})
```

<a id="replaceareablock"></a>
## ReplaceAreaBlock

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域唯一ID
  - srcblockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 区域内的方块类型
  - destblockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 替换的方块类型
  - face:[**`number`**](global.md#lua_type) 方块朝向
  - color:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 颜色
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 将区域内指定类型的方块替换为新的方块类型，支持设置朝向和颜色
- 具体使用案例如下：

```lua
    -- 替换区域内的方块, 200 替换为 203

    local result = Area:ReplaceAreaBlock(area:GetId(), 200, 203)
```

<a id="getallobjsinarearange"></a>
## GetAllObjsInAreaRange

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 起始位置
  - posend:[**`table`**](global.md#lua_type) 末点位置
  - objtype:[**`number`**](global.md#lua_type) 对象类型(ObjType)[**ObjType**](global.md#对象类型)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - objids:[**`table`**](global.md#lua_type) 对象ID组
- 该方法的其他说明： 获取指定位置范围内指定类型的所有对象ID列表
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    -- 获取区域中的全部玩家

    local posBeg, posEnd = Area:GetAreaRectRange(area:GetId())

    local objects = Area:GetAllObjsInAreaRange(posBeg, posEnd, ObjType.Player, worldId)
```

<a id="getallplayersinarearange"></a>
## GetAllPlayersInAreaRange

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 起始位置
  - posend:[**`table`**](global.md#lua_type) 末点位置
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - objids:[**`table`**](global.md#lua_type) 对象ID组
- 该方法的其他说明： 获取指定位置范围内的所有玩家对象ID列表
- 具体使用案例如下：

```lua
    local cAreaId = Area:CreateAreaRectByRange({x = x - 10, y = y, z = z - 10}, {x = x + 10, y = y + 20, z = z + 10}, false, worldId)

    local posBeg, posEnd = Area:GetAreaRectRange(cAreaId)

    local players = Area:GetAllPlayersInAreaRange(posBeg, posEnd, worldId)
```

<a id="getallcreaturesinarearange"></a>
## GetAllCreaturesInAreaRange

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 起始位置
  - posend:[**`table`**](global.md#lua_type) 末点位置
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - objids:[**`table`**](global.md#lua_type) 对象ID组
- 该方法的其他说明： 获取指定位置范围内的所有生物对象ID列表
- 具体使用案例如下：

```lua
    local cAreaId = Area:CreateAreaRectByRange({x = x - 10, y = y, z = z - 10}, {x = x + 10, y = y + 20, z = z + 10}, false, worldId)

    local posBeg, posEnd = Area:GetAreaRectRange(cAreaId)

    local creatures = Area:GetAllCreaturesInAreaRange(posBeg, posEnd, worldId)
```

<a id="fillblockarearange"></a>
## FillBlockAreaRange

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 起始位置
  - posend:[**`table`**](global.md#lua_type) 末点位置
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型
  - face:[**`number`**](global.md#lua_type) 朝向
  - color:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 颜色
  - switch:[**`boolean`**](global.md#lua_type) 是否开启
  - filltype:[**`number`**](global.md#lua_type) 填充类型(AreaFillType)[**AreaFillType**](global.md#区域填充类型)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 用指定方块填充位置范围，支持设置朝向、颜色和填充类型，分帧处理当前帧无法操作填充的方块
- 具体使用案例如下：

```lua
    -- 填充区域内的方块

    local result = Area:FillBlockAreaRange(startPos, endPos, 105, nil, nil, nil, nil, worldId)
```

<a id="clearallblockarearange"></a>
## ClearAllBlockAreaRange

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 起始位置
  - posend:[**`table`**](global.md#lua_type) 末点位置
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型
  - btriggerevent:[**`boolean`**](global.md#lua_type) 是否触发事件
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 清空指定位置范围内的方块，可指定方块类型和是否触发事件
- 具体使用案例如下：

```lua
    local cAreaId = Area:CreateAreaRectByRange({x = x - 10, y = y, z = z - 10}, {x = x + 10, y = y + 20, z = z + 10}, false, worldId)

    local posBeg, posEnd = Area:GetAreaRectRange(cAreaId)

    local result = Area:ClearAllBlockAreaRange(posBeg, posEnd, 205, nil, worldId)
```

<a id="destroyallblock"></a>
## DestroyAllBlock

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
  - blockid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 方块ID或资产ID
  - n:[**`number`**](global.md#lua_type) 销毁数量(不填或者0则全部销毁)
  - candrop:[**`boolean`**](global.md#lua_type) 是否掉落物品
  - btriggerevent:[**`boolean`**](global.md#lua_type) 是否触发事件
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 操作是否成功
- 该方法的其他说明： 破坏指定区域内的方块，可指定方块类型、销毁数量、是否掉落物品和是否触发事件
- 具体使用案例如下：

```lua
    -- 销毁区域内的所有105方块

    local result = Area:DestroyAllBlock(cAreaId, 105)
```

<a id="clonearearange"></a>
## CloneAreaRange

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 起始位置
  - posend:[**`table`**](global.md#lua_type) 末点位置
  - deststartpos:[**`table`**](global.md#lua_type) 目标起始位置
  - itype:[**`number`**](global.md#lua_type) 操作类型
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 操作是否成功
- 该方法的其他说明： 将指定位置范围内的方块复制到目标位置的另一个区域，支持指定操作类型
- 具体使用案例如下：

```lua
    local stPos = {x = x - 10, y = y, z = z - 10}

    local ePos = {x = x + 10, y = y + 10, z = z + 10}

    -- 克隆区域范围

    local isSuccess = Area:CloneAreaRange(stPos, ePos, {x = x + 10, y = y, z = z - 10}, nil, worldId)
```

<a id="replacearearangeblock"></a>
## ReplaceAreaRangeBlock

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 起始位置
  - posend:[**`table`**](global.md#lua_type) 末点位置
  - srcblockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型
  - destblockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 目标方块类型
  - face:[**`number`**](global.md#lua_type) 朝向
  - inair:[**`boolean`**](global.md#lua_type) 是否包括空气方块
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 操作是否成功
- 该方法的其他说明： 将指定位置范围内的源方块类型替换为目标方块类型，支持设置朝向和是否包括空气方块
- 具体使用案例如下：

```lua
    -- 创建测试区域并放置方块

    local cAreaId = Area:CreateAreaRectByRange({x = x - 10, y = y, z = z - 10}, {x = x + 10, y = y + 20, z = z + 10}, false, worldId)

    Block:PlaceBlock(202, x + 2, y + 3, z, FaceDir.PosX, nil, worldId)

    -- 替换区域范围内的方块

    local posBeg, posEnd = Area:GetAreaRectRange(cAreaId)

    local result = Area:ReplaceAreaRangeBlock(posBeg, posEnd, 202, 205, nil, nil, worldId)
```

<a id="getrandomairpos"></a>
## GetRandomAirPos

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 区域起始位置
  - posend:[**`table`**](global.md#lua_type) 区域结束位置
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - pos:[**`table`**](global.md#lua_type) 随机空气位置(x,y,z)
- 该方法的其他说明： 在指定位置范围内随机获取一个空气方块的坐标位置
- 具体使用案例如下：

```lua
    local cAreaId = Area:CreateAreaRectByRange({x = x - 10, y = y, z = z - 10}, {x = x + 10, y = y + 20, z = z + 10}, false, worldId)

    -- 获取区域内随机空气位置

    local posBeg, posEnd = Area:GetAreaRectRange(cAreaId)

    local pos = Area:GetRandomAirPos(posBeg, posEnd, worldId)
```

<a id="getareablocktypes"></a>
## GetAreaBlockTypes

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
- 返回值及类型：
  - ids:[**`table`**](global.md#lua_type) 方块类型ID组
- 该方法的其他说明： 获取指定区域内所有不同的方块类型ID列表
- 具体使用案例如下：

```lua
    -- 获取区域内所有方块类型

    local blockTypes = Area:GetAreaBlockTypes(area:GetId())
```

<a id="getblocknum"></a>
## GetBlockNum

- 参数及类型：
  - areaid:[**`number`**](global.md#lua_type) 区域ID
  - blockid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 方块ID
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 方块数量
- 该方法的其他说明： 统计指定区域内指定类型方块的数量
- 具体使用案例如下：

```lua
    -- 获取区域内方块数量

    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    local blockNum = Area:GetBlockNum(area:GetId(), 202)
```

<a id="checkrangecanplace"></a>
## CheckRangeCanPlace

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 区域起始位置
  - posend:[**`table`**](global.md#lua_type) 区域结束位置
  - blockid:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 方块ID
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否可以放置方块
- 该方法的其他说明： 检查指定位置范围内是否可以放置指定类型的方块
- 具体使用案例如下：

```lua
    local startPos = {x = x + 5, y = y, z = z}

    local endPos = {x = x + 6, y = y + 2, z = z + 1}

    -- 检查范围是否可以放置

    local result = Area:CheckRangeCanPlace(startPos, endPos, 105, worldId)
```

<a id="getrelativeactors"></a>
## GetRelativeActors

- 参数及类型：
  - posbeg:[**`table`**](global.md#lua_type) 区域起始位置
  - posend:[**`table`**](global.md#lua_type) 区域结束位置
  - uin:[**`number`**](global.md#lua_type) 玩家ID
  - relativing:[**`number`**](global.md#lua_type) 关系类型(RelativeCampType)[**RelativeCampType**](global.md#相对阵营)
  - actortype:[**`number`**](global.md#lua_type) 角色(ObjType)[**ObjType**](global.md#对象类型)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 数量
  - ids:[**`table`**](global.md#lua_type) ID数组
- 该方法的其他说明： 获取指定位置范围内与指定玩家具有特定关系的角色对象，返回数量和ID列表
- 具体使用案例如下：

```lua
    local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, worldId)

    local posBeg, posEnd = Area:GetAreaRectRange(area:GetId())

    local num, objs = Area:GetRelativeActors(posBeg, posEnd, playerId, RelativeCampType.Friendly, ObjType.Mob, worldId)
```
