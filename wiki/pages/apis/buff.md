> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/buff.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="状态模块管理接口-buff"></a>
# 状态模块管理接口 `Buff`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [AddBuff(...)](#addbuff) | 附加效果 |
| 2 | [RemoveBuff(...)](#removebuff) | 移除效果 |
| 3 | [ClearAllBuff(...)](#clearallbuff) | 清除所有效果 |
| 4 | [ClearAllBadBuff(...)](#clearallbadbuff) | 清除所有负面效果 |
| 5 | [ClearAllGoodBuff(...)](#clearallgoodbuff) | 清除所有有益效果 |
| 6 | [HasBuff(...)](#hasbuff) | 判断是否有效果 |
| 7 | [GetBuffList(...)](#getbufflist) | 获取效果列表 |
| 8 | [GetBuffNumByBuffid(...)](#getbuffnumbybuffid) | 获取效果数量 |
| 9 | [GetBuffLeftTime(...)](#getbufflefttime) | 获取效果剩余时间 |
| 10 | [GetBuffDefName(...)](#getbuffdefname) | 获取效果名称 |
| 11 | [GetBuffDefDesc(...)](#getbuffdefdesc) | 获取效果描述 |
| 12 | [ReplaceBuff(...)](#replacebuff) | 替换效果 |

<a id="addbuff"></a>
## AddBuff

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 效果ID
  - customticks:[**`number`**](global.md#lua_type) 效果持续时间(-1表示默认配置，0表示无限)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 给对象附加指定效果
- 具体使用案例如下：

```lua
    local result = Buff:AddBuff(playerId, 4001, 20)
```

<a id="removebuff"></a>
## RemoveBuff

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 效果ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 给对象移除指定效果
- 具体使用案例如下：

```lua
    local isRemoveSuccess = Buff:RemoveBuff(playerId, "r5_7483041204932402166_23045")
```

<a id="clearallbuff"></a>
## ClearAllBuff

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 给对象清除所有效果
- 具体使用案例如下：

```lua
    local isSuccess = Buff:ClearAllBuff(playerId)
```

<a id="clearallbadbuff"></a>
## ClearAllBadBuff

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 为对象清除所有负面效果
- 具体使用案例如下：

```lua
    local isSuccess = Buff:ClearAllBadBuff(playerId)
```

<a id="clearallgoodbuff"></a>
## ClearAllGoodBuff

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 为对象清除所有有益效果
- 具体使用案例如下：

```lua
    local isSuccess = Buff:ClearAllGoodBuff(playerId)
```

<a id="hasbuff"></a>
## HasBuff

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 效果ID
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否有该效果
- 该方法的其他说明： 判断对象身上是否有指定效果
- 具体使用案例如下：

```lua
    local isHasBuff = Buff:HasBuff(playerId, 4001)
```

<a id="getbufflist"></a>
## GetBuffList

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 效果数量
  - ids:[**`table`**](global.md#lua_type) 效果ID数组
- 该方法的其他说明： 获取对象身上所有效果的列表
- 具体使用案例如下：

```lua
    local num, arr = Buff:GetBuffList(playerId)
```

<a id="getbuffnumbybuffid"></a>
## GetBuffNumByBuffid

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 效果ID
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 效果数量
- 该方法的其他说明： 获取对象身上指定效果的数量
- 具体使用案例如下：

```lua
    local num = Buff:GetBuffNumByBuffid(playerId, 4001)
```

<a id="getbufflefttime"></a>
## GetBuffLeftTime

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 效果ID
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 剩余时间(秒，0表示永久)
- 该方法的其他说明： 获取对象身上指定效果的剩余时间
- 具体使用案例如下：

```lua
    local time = Buff:GetBuffLeftTime(playerId, 4001)
```

<a id="getbuffdefname"></a>
## GetBuffDefName

- 参数及类型：
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 效果ID
- 返回值及类型：
  - name:[**`string`**](global.md#lua_type) 效果名称
- 该方法的其他说明： 获取状态效果的名称
- 具体使用案例如下：

```lua
    local name = Buff:GetBuffDefName(4001)
```

<a id="getbuffdefdesc"></a>
## GetBuffDefDesc

- 参数及类型：
  - buffid:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 效果ID
- 返回值及类型：
  - value:[**`string`**](global.md#lua_type) 状态效果描述
- 该方法的其他说明： 获取状态效果的描述
- 具体使用案例如下：

```lua
    local desc = Buff:GetBuffDefDesc(4001)
```

<a id="replacebuff"></a>
## ReplaceBuff

- 参数及类型：
  - objid:[**`number`**](global.md#lua_type) 对象ID
  - buffsrc:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 源状态ID
  - buffdst:[**`number`**](global.md#lua_type) / [**`string`**](global.md#lua_type) 目标状态ID
  - customticks:[**`number`**](global.md#lua_type) 持续时间(默认-1)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 将对象身上的源状态替换为目标状态（保持数量一致）
- 具体使用案例如下：

```lua
    local isSuccess = Buff:ReplaceBuff(playerId, 4001, "r5_7483041204932402166_23045", 10)
```
