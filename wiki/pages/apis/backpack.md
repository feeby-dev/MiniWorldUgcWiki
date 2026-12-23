> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/backpack.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="背包模块管理接口-backpack"></a>
# 背包模块管理接口 `Backpack`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetGridItem(...)](#setgriditem) | 设置背包格道具 |
| 2 | [RemoveGridItem(...)](#removegriditem) | 移除背包格道具 |
| 3 | [RemoveGridItemByItemID(...)](#removegriditembyitemid) | 通过道具ID移除背包道具 |
| 4 | [ClearPack(...)](#clearpack) | 清空背包栏 |
| 5 | [ClearAllPack(...)](#clearallpack) | 清空全部背包 |
| 6 | [MoveGridItem(...)](#movegriditem) | 移动背包道具 |
| 7 | [SwapGridItem(...)](#swapgriditem) | 交换背包道具 |
| 8 | [EnoughSpaceForItem(...)](#enoughspaceforitem) | 检查背包空间是否足够 |
| 9 | [CalcSpaceNumForItem(...)](#calcspacenumforitem) | 计算背包剩余空间 |
| 10 | [HasItemByBackpackBar(...)](#hasitembybackpackbar) | 检测背包是否持有道具 |
| 11 | [GetItemNumByBackpackBar(...)](#getitemnumbybackpackbar) | 获取背包栏道具数量 |
| 12 | [GetItemNum(...)](#getitemnum) | 获取背包道具数量 |
| 13 | [GetGridItemID(...)](#getgriditemid) | 获取背包格道具ID |
| 14 | [GetGridItemName(...)](#getgriditemname) | 获取背包格道具名称 |
| 15 | [AddItem(...)](#additem) | 添加道具到背包 |
| 16 | [DiscardItem(...)](#discarditem) | 丢弃背包格道具 |
| 17 | [DiscardItemByID(...)](#discarditembyid) | 通过道具ID丢弃道具 |
| 18 | [ActEquipUpByResID(...)](#actequipupbyresid) | 穿上装备 |
| 19 | [ActEquipOffByEquipID(...)](#actequipoffbyequipid) | 脱下装备 |
| 20 | [ActDestructEquip(...)](#actdestructequip) | 销毁装备 |
| 21 | [CreateItem(...)](#createitem) | 创建道具到背包 |
| 22 | [PlayShortCutIxParticle(...)](#playshortcutixparticle) | 手持道具播放粒子特效 |
| 23 | [StopShortCutIxEffect(...)](#stopshortcutixeffect) | 手持道具停止特效 |
| 24 | [PlayShortCutItemParticle(...)](#playshortcutitemparticle) | 手持指定道具播放粒子特效 |
| 25 | [StopShortCutItemEffect(...)](#stopshortcutitemeffect) | 手持指定道具停止特效 |
| 26 | [GetGridInfos(...)](#getgridinfos) | 批量获取背包格信息 |
| 27 | [LoadGridInfos(...)](#loadgridinfos) | 加载背包和快捷栏格子信息数据 |
| 28 | [DecodeGridInfo(...)](#decodegridinfo) | 解析格子信息 |
| 29 | [EncodeTableGridInfo(...)](#encodetablegridinfo) | 打包格子信息 |
| 30 | [SetGridsLock(...)](#setgridslock) | 设置背包格锁定状态 |
| 31 | [ClearGrids(...)](#cleargrids) | 批量清理背包格 |
| 32 | [SetBackPackNum(...)](#setbackpacknum) | 设置背包数量 |
| 33 | [GetAllBackPackInstanceIds(...)](#getallbackpackinstanceids) | 获取背包所有道具实例ID |
| 34 | [CreateItemInstInBackpack(...)](#createiteminstinbackpack) | 创建道具实例到背包 |
| 35 | [CreateGunInBackpack(...)](#createguninbackpack) | 创建枪械到背包 |
| 36 | [GetInstIdByGridIndex(...)](#getinstidbygridindex) | 根据背包索引获取道具实例ID |
| 37 | [GetGunInstIdInBackpack(...)](#getguninstidinbackpack) | 获取背包所有枪械实例ID |
| 38 | [IsLock(...)](#islock) | 获取背包格是否锁定 |
| 39 | [GetGridAttr(...)](#getgridattr) | 获取背包格属性 |
| 40 | [SetGridAttr(...)](#setgridattr) | 设置背包格属性 |

<a id="setgriditem"></a>
## SetGridItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridid:[**`number`**](global.md#lua_type) 格子ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - num:[**`number`**](global.md#lua_type) 道具数量(默认1)
  - durability:[**`number`**](global.md#lua_type) 耐久值(默认-1)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置背包指定格子中的道具（对应UGC3.0版本）
- 具体使用案例如下：

```lua
    -- 设置快捷栏第一个格子为100，数量为3

    local result = Backpack:SetGridItem(playerId, BackpackBeginIndex.Shortcut, 100, 3)
```

<a id="removegriditem"></a>
## RemoveGridItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridid:[**`number`**](global.md#lua_type) 格子ID
  - num:[**`number`**](global.md#lua_type) 道具数量(默认全部移除)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 移除背包格内一定数量道具
- 具体使用案例如下：

```lua
    -- 移除快捷栏第一个格内1个道具

    local result = Backpack:RemoveGridItem(playerId, BackpackBeginIndex.Shortcut, 1)
```

<a id="removegriditembyitemid"></a>
## RemoveGridItemByItemID

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - num:[**`number`**](global.md#lua_type) 道具数量
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 移除数量（num and num> 0 成功）
- 该方法的其他说明： 移除背包内一定数量道具，通过道具ID移除，默认全部移除
- 具体使用案例如下：

```lua
    -- 移除背包内 1个草块

    local result = Backpack:RemoveGridItemByItemID(playerId, 100, 1)
```

<a id="clearpack"></a>
## ClearPack

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - bartype:[**`number`**](global.md#lua_type) 快捷栏枚举(BackpackType)[**BackpackType**](global.md#玩家背包类型)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 清空指定背包栏中的所有道具
- 具体使用案例如下：

```lua
    -- 清除快捷栏全部道具

    Backpack:ClearPack(playerId, BackpackType.Shortcut)
```

<a id="clearallpack"></a>
## ClearAllPack

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 清空玩家所有背包栏中的道具（包含背包栏、快捷栏、装备栏）
- 具体使用案例如下：

```lua
    local result = Backpack:ClearAllPack(playerId)
```

<a id="movegriditem"></a>
## MoveGridItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridsrc:[**`number`**](global.md#lua_type) 源格子ID
  - griddst:[**`number`**](global.md#lua_type) 目标格子ID
  - num:[**`number`**](global.md#lua_type) 道具数量(默认全部)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 将指定格子的道具移动到目标格子，默认全部转移
- 具体使用案例如下：

```lua
    -- 移动快捷栏第一个格子到第二个格子

    local result = Backpack:MoveGridItem(playerId, BackpackBeginIndex.Shortcut, BackpackBeginIndex.Shortcut + 1)
```

<a id="swapgriditem"></a>
## SwapGridItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridsrc:[**`number`**](global.md#lua_type) 源格子ID
  - griddst:[**`number`**](global.md#lua_type) 目标格子ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 交换两个背包格子中的道具位置
- 具体使用案例如下：

```lua
    -- 交换快捷栏第一个格子和第二个格子

    local result = Backpack:SwapGridItem(playerId, BackpackBeginIndex.Shortcut, BackpackBeginIndex.Shortcut + 1)
```

<a id="enoughspaceforitem"></a>
## EnoughSpaceForItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - num:[**`number`**](global.md#lua_type) 道具数量(默认1)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否有足够空间
- 该方法的其他说明： 检查背包（包含背包栏、快捷栏）是否有足够的空间存放指定数量的道具
- 具体使用案例如下：

```lua
    local result = Backpack:EnoughSpaceForItem(playerId, 12005, 1)
```

<a id="calcspacenumforitem"></a>
## CalcSpaceNumForItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 可以存放的数量
- 该方法的其他说明： 计算背包（包含背包栏、快捷栏）能存放指定道具的剩余总数量
- 具体使用案例如下：

```lua
    local spaceNum = Backpack:CalcSpaceNumForItem(playerId, 12005)
```

<a id="hasitembybackpackbar"></a>
## HasItemByBackpackBar

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - bartype:[**`number`**](global.md#lua_type) 快捷栏枚举(BackpackType)[**BackpackType**](global.md#玩家背包类型)
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否持有
  - id:[**`number`**](global.md#lua_type) 道具所在格子ID（如果持有）
- 该方法的其他说明： 检测指定背包栏中是否持有指定道具
- 具体使用案例如下：

```lua
    -- 快捷栏是否有草块

    local result = Backpack:HasItemByBackpackBar(playerId, BackpackType.Shortcut, 100)
```

<a id="getitemnumbybackpackbar"></a>
## GetItemNumByBackpackBar

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - bartype:[**`number`**](global.md#lua_type) 快捷栏枚举(BackpackType)[**BackpackType**](global.md#玩家背包类型)
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 道具总数量
  - ids:[**`table`**](global.md#lua_type) 装有道具的格子ID数组
- 该方法的其他说明： 获取指定背包栏中指定道具的总数量，并返回装有该道具的格子ID数组
- 具体使用案例如下：

```lua
    local itemNum, grids = Backpack:GetItemNumByBackpackBar(playerId, BackpackType.Shortcut, 100)
```

<a id="getitemnum"></a>
## GetItemNum

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - isAddEquip:[**`boolean`**](global.md#lua_type) 是否包含装备栏(默认True)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 道具总数量
  - ids:[**`table`**](global.md#lua_type) 装有道具的格子ID数组
- 该方法的其他说明： 获取背包中指定道具的总数量，并返回装有该道具的格子ID数组（可选择是否包含装备栏）
- 具体使用案例如下：

```lua
    -- 获取道具的数量，包含装备栏

    local itemNum = Backpack:GetItemNum(playerId, 12202)

    -- 获取道具的数量，不包含装备栏

    local itemNum2 = Backpack:GetItemNum(playerId, 12202, false)
```

<a id="getgriditemid"></a>
## GetGridItemID

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridid:[**`number`**](global.md#lua_type) 格子ID (BackpackBeginIndex.Shortcut + 0 是快捷栏第一个格子)[**BackpackBeginIndex**](global.md#背包起始索引)
- 返回值及类型：
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - num:[**`number`**](global.md#lua_type) 道具数量（无道具时数量为0，itemid为0）
- 该方法的其他说明： 获取指定背包格子中的道具ID和数量
- 具体使用案例如下：

```lua
    local gridItemID = Backpack:GetGridItemID(playerId, BackpackBeginIndex.Shortcut)
```

<a id="getgriditemname"></a>
## GetGridItemName

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridid:[**`number`**](global.md#lua_type) 格子ID
- 返回值及类型：
  - name:[**`string`**](global.md#lua_type) 道具名称
- 该方法的其他说明： 获取指定背包格子中道具的名称
- 具体使用案例如下：

```lua
    -- 获取快捷栏第一个格子物品名称

    local gridItemName = Backpack:GetGridItemName(playerId, BackpackBeginIndex.Shortcut)
```

<a id="additem"></a>
## AddItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - num:[**`number`**](global.md#lua_type) 道具数量
  - prioritytype:[**`number`**](global.md#lua_type) 优先存放位置（1优先快捷栏，2优先背包栏，默认1）
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 成功添加的数量
- 该方法的其他说明： 向玩家背包添加指定数量的道具（可指定优先存放位置）
- 具体使用案例如下：

```lua
    -- 创建物品，只添加能放入的数量

    local successNum = Backpack:AddItem(playerId, 100, 10)
```

<a id="discarditem"></a>
## DiscardItem

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridid:[**`number`**](global.md#lua_type) 格子ID
  - num:[**`number`**](global.md#lua_type) 道具数量
  - ablePick:[**`boolean`**](global.md#lua_type) 是否允许拾取
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 丢弃指定背包格子中的道具，可设置是否允许拾取
- 具体使用案例如下：

```lua
    local result = Backpack:DiscardItem(playerId, gridIndex, 1)
```

<a id="discarditembyid"></a>
## DiscardItemByID

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具ID
  - itemnum:[**`number`**](global.md#lua_type) 道具数量
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 通过道具ID丢弃背包中指定数量的道具
- 具体使用案例如下：

```lua
    local result = Backpack:DiscardItemByID(playerId, itemid)
```

<a id="actequipupbyresid"></a>
## ActEquipUpByResID

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - frompos:[**`number`**](global.md#lua_type) 格子ID（可不传，如果不为nil则必须和itemid一致）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让玩家穿上指定装备（自动从背包或快捷栏查找并装备）
- 具体使用案例如下：

```lua
    local result = Backpack:ActEquipUpByResID(playerId, 12202)
```

<a id="actequipoffbyequipid"></a>
## ActEquipOffByEquipID

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - grid:[**`number`**](global.md#lua_type) 装备栏ID（EquipStartIndex + EquipSlotType.Head是装备栏第一个格子，EquipSlotType.Weapon无效）[**EquipSlotType**](global.md#装备部位类型)
  - togrid:[**`number`**](global.md#lua_type) 目标格子ID（可不传，如果不为nil则必须是空格子）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 让玩家脱下指定装备栏中的装备（可指定移动到目标格子，否则自动寻找空格子或丢弃）
- 具体使用案例如下：

```lua
    -- 卸下装备的皮胸甲

    -- 头盔1（BackpackBeginIndex.Equip），胸甲2，护腿3，靴子4，披风5

    local result = Backpack:ActEquipOffByEquipID(playerId, BackpackBeginIndex.Equip + 1)
```

<a id="actdestructequip"></a>
## ActDestructEquip

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - grid:[**`number`**](global.md#lua_type) 装备栏ID（EquipStartIndex + EquipSlotType.Head是装备栏第一个格子，EquipSlotType.Weapon无效）[**EquipSlotType**](global.md#装备部位类型)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 销毁指定装备栏中的装备
- 具体使用案例如下：

```lua
    -- 销毁装备栏的皮胸甲

    local result = Backpack:ActDestructEquip(playerId, BackpackBeginIndex.Equip + 1)
```

<a id="createitem"></a>
## CreateItem

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具类型
  - itemnum:[**`number`**](global.md#lua_type) 道具数量
  - ipos:[**`number`**](global.md#lua_type) 优先存放的位置
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 创建指定数量的道具到玩家背包（可指定优先存放位置，背包满时生成掉落物）
- 具体使用案例如下：

```lua
    -- 创建物品，默认放快捷栏跟背包栏（放不下会掉落在地上）

    Backpack:CreateItem(playerId, 100, 3)

    -- 创建物品，默认放快捷栏（快捷栏放不下会掉落在地上）

    Backpack:CreateItem(playerId, 100, 2, BackpackType.Shortcut)

    -- 创建皮胸甲，直接装备上，装备不上会掉落

    Backpack:CreateItem(playerId, 12202, 1, BackpackType.Equip)
```

<a id="playshortcutixparticle"></a>
## PlayShortCutIxParticle

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - effectids:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 特效ID或特效名称或ID数组
  - offset:[**`table`**](global.md#lua_type) 偏移向量{x,y,z}
  - rot:[**`table`**](global.md#lua_type) 旋转向量{x,y,z}
  - scale:[**`table`**](global.md#lua_type) 缩放向量{x,y,z}
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 在玩家手持道具上播放粒子特效（可设置偏移、旋转和缩放）
- 具体使用案例如下：

```lua
    -- 播放手持特效， 偏移量(0, 1, 0)， 不旋转， 缩放(2, 2, 2)

    local result = Backpack:PlayShortCutIxParticle(playerId, 1011, {x = 0, y = 1, z = 0}, nil, {x = 2, y = 2, z = 2})
```

<a id="stopshortcutixeffect"></a>
## StopShortCutIxEffect

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - effectids:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 特效ID或特效名称或ID数组
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 停止玩家手持道具上播放的特效
- 具体使用案例如下：

```lua
    -- 停止当前选中快捷栏道具上的特效

    local stopResult = Backpack:StopShortCutIxEffect(playerId, 1011)
```

<a id="playshortcutitemparticle"></a>
## PlayShortCutItemParticle

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) 道具类型
  - effectids:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 特效ID或特效名称或ID数组
  - offset:[**`table`**](global.md#lua_type) 偏移向量{x,y,z}
  - rot:[**`table`**](global.md#lua_type) 旋转向量{x,y,z}
  - scale:[**`table`**](global.md#lua_type) 缩放向量{x,y,z}
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 在玩家手持指定道具时播放粒子特效（可设置偏移、旋转和缩放）
- 具体使用案例如下：

```lua
    -- 播放手持能量剑时候播放特效1011， 不偏移量， 不旋转， 不缩放

    local result = Backpack:PlayShortCutItemParticle(playerId, 12005, 1011)
```

<a id="stopshortcutitemeffect"></a>
## StopShortCutItemEffect

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - itemid:[**`number`**](global.md#lua_type) 道具类型
  - effectids:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 特效ID或特效名称或ID数组
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 停止玩家手持指定类型道具时播放的特效
- 具体使用案例如下：

```lua
    -- 停止当前选中快捷栏的能量剑特效

    local stopResult = Backpack:StopShortCutItemEffect(playerId, 12005, 1011)
```

<a id="getgridinfos"></a>
## GetGridInfos

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - begingridId:[**`number`**](global.md#lua_type) 开始格子ID
  - endgridId:[**`number`**](global.md#lua_type) 结束格子ID
- 返回值及类型：
  - value:[**`string`**](global.md#lua_type) 格子信息字符串（nil表示失败，否则成功）
- 该方法的其他说明： 批量获取背包和快捷栏连续格子的信息数据（需要连续格子否则返回nil）
- 具体使用案例如下：

```lua
    local result = Backpack:GetGridInfos(playerId, BackpackBeginIndex.Inventory, BackpackBeginIndex.Inventory + 29)
```

<a id="loadgridinfos"></a>
## LoadGridInfos

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridinfo:[**`string`**](global.md#lua_type) 格子信息字符串（由GetGridInfos返回）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 加载背包和快捷栏格子信息数据（需要相应格子没有道具否则会加载失败）
- 具体使用案例如下：

```lua
    local sGridInfos = Backpack:GetGridInfos(playerId, BackpackBeginIndex.Inventory, BackpackBeginIndex.Inventory + 29)

    Backpack:ClearGrids(playerId, BackpackBeginIndex.Inventory, BackpackBeginIndex.Inventory + 29)

    local result = false

    if sGridInfos then

        result = Backpack:LoadGridInfos(playerId, sGridInfos)

    end
```

<a id="decodegridinfo"></a>
## DecodeGridInfo

- 参数及类型：
  - str:[**`string`**](global.md#lua_type) GetGridInfos打包字符串
- 返回值及类型：
  - obj:[**`table`**](global.md#lua_type) 解析后的数组（数组元素包含index格子ID、info格子详细信息、itemid物品ID、num数量，nil表示解析失败）
- 该方法的其他说明： 解析格子信息数据（将GetGridInfos返回的字符串解析为表格）
- 具体使用案例如下：

```lua
    local result = nil

    local sGridInfos = Backpack:GetGridInfos(playerId, BackpackBeginIndex.Inventory, BackpackBeginIndex.Inventory + 29)

    if sGridInfos then

        result = Backpack:DecodeGridInfo(sGridInfos)

    end
```

<a id="encodetablegridinfo"></a>
## EncodeTableGridInfo

- 参数及类型：
  - infos:[**`table`**](global.md#lua_type) DecodeGridInfo解析后的数据
- 返回值及类型：
  - value:[**`string`**](global.md#lua_type) 打包后的字符串（nil表示打包失败，否则成功）
- 该方法的其他说明： 将解析的格子信息数据打包为字符串
- 具体使用案例如下：

```lua
    local result = nil

    local sGridInfos = Backpack:GetGridInfos(playerId, BackpackBeginIndex.Inventory, BackpackBeginIndex.Inventory + 29)

    if sGridInfos then

        local infos = Backpack:DecodeGridInfo(sGridInfos)

        if infos then

            result = Backpack:EncodeTableGridInfo(infos)

        end

    end
```

<a id="setgridslock"></a>
## SetGridsLock

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - begingridId:[**`number`**](global.md#lua_type) 开始格子ID
  - endgridId:[**`number`**](global.md#lua_type) 结束格子ID
  - lock:[**`boolean`**](global.md#lua_type) 是否锁定（true锁定，false解锁）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置背包和快捷栏连续格子的锁定状态（需要连续格子否则返回失败）
- 具体使用案例如下：

```lua
    local result = Backpack:SetGridsLock(playerId, BackpackBeginIndex.Inventory, BackpackBeginIndex.Inventory + 29, true)
```

<a id="cleargrids"></a>
## ClearGrids

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - begingridId:[**`number`**](global.md#lua_type) 开始格子ID
  - endgridId:[**`number`**](global.md#lua_type) 结束格子ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 批量清理背包连续格子的数据（需要连续格子否则返回失败）
- 具体使用案例如下：

```lua
    local result = Backpack:ClearGrids(playerId, BackpackBeginIndex.Shortcut, BackpackBeginIndex.Shortcut + 7)
```

<a id="setbackpacknum"></a>
## SetBackPackNum

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - num:[**`number`**](global.md#lua_type) 背包格子数量（范围0-100）
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置玩家背包的格子数量（范围0-100）
- 具体使用案例如下：

```lua
    --设置玩家背包格子数量是33,最大100

    local result = Backpack:SetBackPackNum(playerId, 33)
```

<a id="getallbackpackinstanceids"></a>
## GetAllBackPackInstanceIds

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - bartype:[**`number`**](global.md#lua_type) 快捷栏枚举(BackpackType)[**BackpackType**](global.md#玩家背包类型)
- 返回值及类型：
  - ids:[**`table`**](global.md#lua_type) 道具实例ID数组
- 该方法的其他说明： 获取指定背包栏中所有道具实例的ID列表
- 具体使用案例如下：

```lua
    local result = Backpack:GetAllBackPackInstanceIds(playerId, BackpackType.Inventory)
```

<a id="createiteminstinbackpack"></a>
## CreateItemInstInBackpack

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具ID
  - gridIndex:[**`number`**](global.md#lua_type) / nil 格子索引（nil表示自动选择）
- 返回值及类型：
  - id:[**`string`**](global.md#lua_type) 道具实例ID
- 该方法的其他说明： 在玩家的背包内创建一个道具实例（格子未锁定才能创建）
- 具体使用案例如下：

```lua
    local itemid = 12005

    local gridIndex = BackpackBeginIndex.Shortcut+1

    local instId = Backpack:CreateItemInstInBackpack(playerId, itemid, gridIndex)

    if instId then

        print("创建物品实例", instId)

    end
```

<a id="createguninbackpack"></a>
## CreateGunInBackpack

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - itemid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 道具ID
  - gridIndex:[**`number`**](global.md#lua_type) / nil 格子索引（nil表示自动选择）
- 返回值及类型：
  - id:[**`string`**](global.md#lua_type) 道具实例ID
- 该方法的其他说明： 在玩家的背包内创建一把实例化的枪械（格子未锁定才能创建）
- 具体使用案例如下：

```lua
    local gunItemId = "r2_7485931052202679286_22924" --完全自定义枪械道具ID

    local result = Backpack:CreateGunInBackpack(playerId, gunItemId, BackpackBeginIndex.Inventory + 1)

    if result then

        print("创建枪械实例", result)

    end
```

<a id="getinstidbygridindex"></a>
## GetInstIdByGridIndex

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - gridIndex:[**`number`**](global.md#lua_type) 背包索引
- 返回值及类型：
  - id:[**`string`**](global.md#lua_type) 道具实例ID
- 该方法的其他说明： 根据背包索引获取道具实例ID（格子未锁定才能获取）
- 具体使用案例如下：

```lua
    local result = Backpack:GetInstIdByGridIndex(playerId, gridIndex)
```

<a id="getguninstidinbackpack"></a>
## GetGunInstIdInBackpack

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ids:[**`table`**](global.md#lua_type) 枪械实例ID数组
- 该方法的其他说明： 获取背包中所有实例化的枪械ID列表（仅返回未锁定格子的枪械）
- 具体使用案例如下：

```lua
    local result = Backpack:GetGunInstIdInBackpack(playerId)
```

<a id="islock"></a>
## IsLock

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家Uin
  - gridIndex:[**`number`**](global.md#lua_type) 格子索引
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否锁定（参数错误返回true）
- 该方法的其他说明： 获取背包格子是否锁定（1.48+版本，参数错误返回true）
- 具体使用案例如下：

```lua
    local result = Backpack:IsLock(playerId, BackpackBeginIndex.Inventory)
```

<a id="getgridattr"></a>
## GetGridAttr

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridid:[**`number`**](global.md#lua_type) 格子ID
  - attr:[**`number`**](global.md#lua_type) 属性枚举(GridAttr)[**GridAttr**](global.md#ItemId)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 属性值
- 该方法的其他说明： 获取背包格子的指定属性值（支持道具数量、耐久度、韧性）
- 具体使用案例如下：

```lua
    local num = Backpack:GetGridAttr(playerId, gridid, GridAttr.ItemNum)
```

<a id="setgridattr"></a>
## SetGridAttr

- 参数及类型：
  - playerid:[**`number`**](global.md#lua_type) 玩家ID
  - gridid:[**`number`**](global.md#lua_type) 格子ID
  - attr:[**`number`**](global.md#lua_type) 属性枚举(GridAttr)[**GridAttr**](global.md#ItemId)
  - value:[**`number`**](global.md#lua_type) 属性值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置背包格子的指定属性值（支持道具数量、耐久度、韧性，会自动限制在有效范围内）
- 具体使用案例如下：

```lua
    Backpack:SetGridItem(playerId, gridid, 100, 1)

    local ret = Backpack:SetGridAttr(playerId, gridid, GridAttr.ItemNum, 2)
```
