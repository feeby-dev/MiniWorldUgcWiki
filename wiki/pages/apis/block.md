> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/block.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="方块模块管理接口-block"></a>
# 方块模块管理接口 `Block`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [IsSolidBlock(...)](#issolidblock) | 判断是否为固体方块 |
| 2 | [IsLiquidBlock(...)](#isliquidblock) | 判断是否为液体方块 |
| 3 | [IsAirBlock(...)](#isairblock) | 判断是否为空气方块 |
| 4 | [GetBlockID(...)](#getblockid) | 获取方块类型ID |
| 5 | [DestroyBlock(...)](#destroyblock) | 摧毁方块 |
| 6 | [PlaceBlock(...)](#placeblock) | 放置方块 |
| 7 | [ReplaceBlock(...)](#replaceblock) | 替换方块 |
| 8 | [SetBlockData(...)](#setblockdata) | 设置方块数据 |
| 9 | [GetBlockData(...)](#getblockdata) | 获取方块数据 |
| 10 | [GetBlockDir(...)](#getblockdir) | 获取方块朝向 |
| 11 | [PlayAnim(...)](#playanim) | 播放方块动作 |
| 12 | [SetBlockSettingAttState(...)](#setblocksettingattstate) | 设置方块属性状态 |
| 13 | [GetBlockSettingAttState(...)](#getblocksettingattstate) | 获取方块属性状态 |
| 14 | [GetBlockSwitchStatus(...)](#getblockswitchstatus) | 获取功能方块开关状态 |
| 15 | [SetBlockSwitchStatus(...)](#setblockswitchstatus) | 设置功能方块开关状态 |
| 16 | [GetBlockPowerStatus(...)](#getblockpowerstatus) | 获取方块通电状态 |
| 17 | [RandomBlockID(...)](#randomblockid) | 随机获取方块ID |
| 18 | [GetBlockDefName(...)](#getblockdefname) | 获取方块名称 |
| 19 | [GetBlockDefDesc(...)](#getblockdefdesc) | 获取方块描述 |
| 20 | [ReplaceBluePrint(...)](#replaceblueprint) | 放置蓝图 |
| 21 | [PlayCrackEffect(...)](#playcrackeffect) | 播放方块裂纹特效 |
| 22 | [PlayDestroyEffect(...)](#playdestroyeffect) | 播放方块损毁特效 |
| 23 | [GetBlockDropItemType(...)](#getblockdropitemtype) | 获取方块掉落物信息 |
| 24 | [GetBlockDropExp(...)](#getblockdropexp) | 获取方块采集经验 |
| 25 | [SetBlockColor(...)](#setblockcolor) | 设置方块颜色 |
| 26 | [SetBlockDir(...)](#setblockdir) | 设置方块方向 |
| 27 | [GetFacade(...)](#getfacade) | 获取方块类型外观 |
| 28 | [SetBlockTextureColor(...)](#setblocktexturecolor) | 设置方块纹理颜色 |

<a id="issolidblock"></a>
## IsSolidBlock

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否为固体方块
- 该方法的其他说明： 判断指定位置的方块是否为固体方块
- 具体使用案例如下：

```lua
    local isSolidBlock = Block:IsSolidBlock(pos.x, pos.y, pos.z, pos.worldId)
```

<a id="isliquidblock"></a>
## IsLiquidBlock

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否为液体方块
- 该方法的其他说明： 判断指定位置的方块是否为液体方块
- 具体使用案例如下：

```lua
    local isLiquidBlock = Block:IsLiquidBlock(pos.x, pos.y, pos.z, pos.worldId)
```

<a id="isairblock"></a>
## IsAirBlock

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否为空气方块
- 该方法的其他说明： 判断指定位置的方块是否为空气方块
- 具体使用案例如下：

```lua
    local worldId = Actor:GetObjWorldId(playerId)

    local isAirBlock = Block:IsAirBlock(pos.x, pos.y, pos.z, worldId)
```

<a id="getblockid"></a>
## GetBlockID

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - id:[**`number`**](global.md#lua_type) 方块类型ID
- 该方法的其他说明： 获取指定位置的方块类型ID
- 具体使用案例如下：

```lua
    local blockID = Block:GetBlockID(pos.x, pos.y, pos.z, pos.worldId)
```

<a id="destroyblock"></a>
## DestroyBlock

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - dropitem:[**`boolean`**](global.md#lua_type) 是否掉落物品(默认false)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
  - btrigger:[**`boolean`**](global.md#lua_type) 是否触发全局事件(默认true)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 摧毁指定位置的方块
- 具体使用案例如下：

```lua
            Block:DestroyBlock(pos.x, pos.y, pos.z, false, worldId)
```

<a id="placeblock"></a>
## PlaceBlock

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - face:[**`number`**](global.md#lua_type) 朝向(默认0)
  - color:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
  - btrigger:[**`boolean`**](global.md#lua_type) 是否触发全局事件(默认true)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 在指定位置放置方块（支持颜色方块）
- 具体使用案例如下：

```lua
        -- 摆放方块，376 是方块ID，x, y, z 是位置，FaceDir.PosX 是方向，0XFFFFFF 是颜色

        local success1 = Block:PlaceBlock(376, pos.x, pos.y, pos.z, FaceDir.PosX, nil, worldId)

        -- 创建颜色方块

        local success2 = Block:PlaceBlock(605, pos.x + 1, pos.y, pos.z, FaceDir.PosX, 0XFFFFFF, worldId)
```

<a id="replaceblock"></a>
## ReplaceBlock

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - face:[**`number`**](global.md#lua_type) 朝向(默认0)
  - color:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
  - btrigger:[**`boolean`**](global.md#lua_type) 是否触发全局事件(默认true)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 替换指定位置的方块（支持颜色方块）
- 具体使用案例如下：

```lua
    local success = Block:ReplaceBlock(105, pos.x, pos.y, pos.z, nil, nil, pos.worldId)
```

<a id="setblockdata"></a>
## SetBlockData

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - data:[**`number`**](global.md#lua_type) 方块数据
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置指定位置方块的data数据（更新当前位置方块）
- 具体使用案例如下：

```lua
        local result = Block:SetBlockData(x, y, z, testData, worldId)
```

<a id="getblockdata"></a>
## GetBlockData

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 方块data数据值
- 该方法的其他说明： 获取指定位置方块的data数据
- 具体使用案例如下：

```lua
    local blockData = Block:GetBlockData(pos.x, pos.y, pos.z, pos.worldId)
```

<a id="getblockdir"></a>
## GetBlockDir

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 方块朝向（FaceDir枚举）
- 该方法的其他说明： 获取指定位置方块的朝向
- 具体使用案例如下：

```lua
    local blockDir = Block:GetBlockDir(pos.x, pos.y, pos.z, pos.worldId)
```

<a id="playanim"></a>
## PlayAnim

- 参数及类型：
  - pos:[**`table`**](global.md#lua_type) 位置坐标{x=x,y=y,z=z}
  - animid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 动作ID
  - speed:[**`number`**](global.md#lua_type) 播放速度(默认1)
  - loop:[**`number`**](global.md#lua_type) 循环模式(AnimMode枚举)[**AnimMode**](global.md#动作播放方式)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 播放指定位置方块的动作动画
- 具体使用案例如下：

```lua
        local result = Block:PlayAnim({x = x, y = y, z = z}, 1, 1, AnimMode.Loop, worldId)
```

<a id="setblocksettingattstate"></a>
## SetBlockSettingAttState

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
  - atttype:[**`number`**](global.md#lua_type) 属性枚举(BlockLimits)[**BlockLimits**](global.md#方块权限)
  - switch:[**`boolean`**](global.md#lua_type) 是否开启
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置方块类型的属性状态（全局设置）
- 具体使用案例如下：

```lua
    -- 设置爆炸抗性打开

    local success = Block:SetBlockSettingAttState(100, BlockAttr.ExplodeResistance, true, worldId)
```

<a id="getblocksettingattstate"></a>
## GetBlockSettingAttState

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
  - atttype:[**`number`**](global.md#lua_type) 属性枚举(BlockLimits)[**BlockLimits**](global.md#方块权限)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否开启
- 该方法的其他说明： 获取方块类型的属性状态（全局设置）
- 具体使用案例如下：

```lua
    local state = Block:GetBlockSettingAttState(100, BlockAttr.ExplodeResistance, worldId)
```

<a id="getblockswitchstatus"></a>
## GetBlockSwitchStatus

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否开启
- 该方法的其他说明： 获取指定位置功能方块的开关状态
- 具体使用案例如下：

```lua
    local status = Block:GetBlockSwitchStatus(pos.x, pos.y, pos.z, worldId)
```

<a id="setblockswitchstatus"></a>
## SetBlockSwitchStatus

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - isactive:[**`boolean`**](global.md#lua_type) 是否开启
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置指定位置功能方块的开关状态
- 具体使用案例如下：

```lua
        local result = Block:SetBlockSwitchStatus(x, y, z, true, worldId)
```

<a id="getblockpowerstatus"></a>
## GetBlockPowerStatus

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否通电
- 该方法的其他说明： 获取指定位置方块的通电状态
- 具体使用案例如下：

```lua
    local status = Block:GetBlockPowerStatus(pos.x, pos.y, pos.z, pos.worldId)
```

<a id="randomblockid"></a>
## RandomBlockID

- 参数及类型： 无参数
- 返回值及类型：
  - id:[**`number`**](global.md#lua_type) 随机的方块类型ID
- 该方法的其他说明： 在资源库里随机获取一个方块类型ID
- 具体使用案例如下：

```lua
    local blockID = Block:RandomBlockID()
```

<a id="getblockdefname"></a>
## GetBlockDefName

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
- 返回值及类型：
  - name:[**`string`**](global.md#lua_type) 方块名称
- 该方法的其他说明： 获取方块类型的名称
- 具体使用案例如下：

```lua
    local blockDefName = Block:GetBlockDefName(100)
```

<a id="getblockdefdesc"></a>
## GetBlockDefDesc

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID
- 返回值及类型：
  - value:[**`string`**](global.md#lua_type) 方块描述
- 该方法的其他说明： 获取方块类型的描述
- 具体使用案例如下：

```lua
    local blockDefDesc = Block:GetBlockDefDesc(100)
```

<a id="replaceblueprint"></a>
## ReplaceBluePrint

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - blueprint:[**`string`**](global.md#lua_type) 蓝图资源ID
  - angle:[**`number`**](global.md#lua_type) 旋转角度
  - mirror:[**`boolean`**](global.md#lua_type) 是否镜像
  - placeMode:[**`boolean`**](global.md#lua_type) 是否蓝图区域全部覆盖
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 在指定位置放置蓝图
- 具体使用案例如下：

```lua
    local blueprint = "1,bp6666_1712476688_0_,"

    local result = Block:ReplaceBluePrint(x + 5, y, z + 5, blueprint, 90, false, false, worldId)
```

<a id="playcrackeffect"></a>
## PlayCrackEffect

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - process:[**`number`**](global.md#lua_type) 进度(-1~10)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 播放指定位置方块的裂纹特效
- 具体使用案例如下：

```lua
        local result = Block:PlayCrackEffect(x, y, z, 5, worldId)
```

<a id="playdestroyeffect"></a>
## PlayDestroyEffect

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 播放指定位置方块的损毁特效
- 具体使用案例如下：

```lua
        local result = Block:PlayDestroyEffect(x, y, z, worldId)
```

<a id="getblockdropitemtype"></a>
## GetBlockDropItemType

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块ID
  - itype:[**`number`**](global.md#lua_type) 类型（1手持敲方块，2手持道具正确，3手持道具不正确）
- 返回值及类型：
  - obj:[**`table`**](global.md#lua_type) 掉落道具信息{itemid,itemnum,odds} 道具ID、数量、概率
- 该方法的其他说明： 获取方块掉落物信息
- 具体使用案例如下：

```lua
    -- 1手持敲方块，2手持道具正确，3手持道具不正确

    local tb = Block:GetBlockDropItemType(100, 1)

    if tb then

        print("获取方块掉落物品类型", tb[1])

        print("获取方块掉落物品数量", tb[2])

        print("获取方块掉落物品概率", tb[3])

    end
```

<a id="getblockdropexp"></a>
## GetBlockDropExp

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块ID
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 经验值
- 该方法的其他说明： 获取方块的采集经验值
- 具体使用案例如下：

```lua
    local exp = Block:GetBlockDropExp(100)
```

<a id="setblockcolor"></a>
## SetBlockColor

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - color:[**`number`**](global.md#lua_type) 颜色值
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置指定位置方块的颜色（仅支持颜色方块）
- 具体使用案例如下：

```lua
    local success = Block:SetBlockColor(pos.x, pos.y, pos.z, 0XFF0000, pos.worldId)
```

<a id="setblockdir"></a>
## SetBlockDir

- 参数及类型：
  - x:[**`number`**](global.md#lua_type) 位置X坐标
  - y:[**`number`**](global.md#lua_type) 位置Y坐标
  - z:[**`number`**](global.md#lua_type) 位置Z坐标
  - dir:[**`number`**](global.md#lua_type) 方向值(FaceDir枚举)[**FaceDir**](global.md#朝向)
  - worldId:[**`number`**](global.md#lua_type) 星球id(默认当前主机所在星球)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置指定位置方块的方向
- 具体使用案例如下：

```lua
    local success = Block:SetBlockDir(pos.x, pos.y, pos.z, FaceDir.PosZ, pos.worldId)
```

<a id="getfacade"></a>
## GetFacade

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 方块类型ID或方块预制ID
- 返回值及类型：
  - value:[**`string`**](global.md#lua_type) 方块类型外观
- 该方法的其他说明： 获取方块类型的外观
- 具体使用案例如下：

```lua
    -- 官方默认方块示例

    local facade1 = Block:GetFacade(100)

    -- 自定义方块示例

    local facade2 = Block:GetFacade('r0_7495946400275515402_23048')
```

<a id="setblocktexturecolor"></a>
## SetBlockTextureColor

- 参数及类型：
  - blockid:[**`number`**](global.md#lua_type) 方块ID
  - color:number:颜色值(0:还原默认颜色)
  - alpha:[**`number`**](global.md#lua_type) 混合比例(0-100)
  - slotindex:[**`number`**](global.md#lua_type) 材质槽索引(默认1)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 设置方块纹理颜色（仅支持草块、土块、树叶、花草等方块，其它方块暂不支持；设置后不会存档；玩法转编辑后需要重进地图才可还原）
- 具体使用案例如下：

```lua
        local result = Block:SetBlockTextureColor(376, 0xffffff, 1, 1)
```
