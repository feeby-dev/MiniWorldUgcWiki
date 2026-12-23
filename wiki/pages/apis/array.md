> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/array.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="数组变量数据管理接口-array"></a>
# 数组变量数据管理接口 `Array`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetValue(...)](#setvalue) | 设置数组值 |
| 2 | [InsertValue(...)](#insertvalue) | 插入数组值 |
| 3 | [ReplaceValue(...)](#replacevalue) | 替换数组值 |
| 4 | [GetValue(...)](#getvalue) | 获取数组值 |
| 5 | [GetIndexByValue(...)](#getindexbyvalue) | 获取值对应的索引位置 |
| 6 | [RemoveByValue(...)](#removebyvalue) | 删除数组值 |
| 7 | [Remove(...)](#remove) | 删除数组值 |
| 8 | [Clear(...)](#clear) | 清空数组 |
| 9 | [Sort(...)](#sort) | 数组排序 |
| 10 | [GetSize(...)](#getsize) | 获取数组长度 |
| 11 | [GetAllValue(...)](#getallvalue) | 获取数组所有数据 |
| 12 | [GetMax(...)](#getmax) | 获取数组最大值 |
| 13 | [GetMin(...)](#getmin) | 获取数组最小值 |
| 14 | [RandomValue(...)](#randomvalue) | 获取数组随机值 |
| 15 | [HasValue(...)](#hasvalue) | 数组是否有值 |
| 16 | [HasValueByNo(...)](#hasvaluebyno) | 数组索引是否有值 |
| 17 | [InsertValues(...)](#insertvalues) | 数组合并插入 |
| 18 | [RemoveByValues(...)](#removebyvalues) | 删除数组中相同值 |
| 19 | [GetCountByValue(...)](#getcountbyvalue) | 获取值出现次数 |
| 20 | [IncreasesValue(...)](#increasesvalue) | 增加数组值 |

<a id="setvalue"></a>
## SetValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:any具体值
  - index:[**`number`**](global.md#lua_type) 索引
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置数组指定索引位置的值，索引值不允许大于数组当前大小
- 具体使用案例如下：

```lua
    -- 将数值组的索引1位置的值设置为44

    Data.Array:SetValue(ARRAY_ID, nil, 44, 1)
```

<a id="insertvalue"></a>
## InsertValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:any具体值
  - index:[**`number`**](global.md#lua_type) 索引(可选，为空则添加到末尾)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否插入成功
- 该方法的其他说明： 在数组指定索引位置插入数据，如果索引为空则添加到数组末尾
- 具体使用案例如下：

```lua
    -- 末尾插入数字5

    Data.Array:InsertValue(ARRAY_ID, nil, 5)

    -- 在索引1位置插入数字4

    Data.Array:InsertValue(ARRAY_ID, nil, 4, 1)
```

<a id="replacevalue"></a>
## ReplaceValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:any新值
  - oldValue:any旧值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否替换成功
- 该方法的其他说明： 在数组中查找并替换指定旧值为新值
- 具体使用案例如下：

```lua
    -- 将数值组的全部5替换为55

    Data.Array:ReplaceValue(ARRAY_ID, nil, 55, 5)
```

<a id="getvalue"></a>
## GetValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - index:[**`number`**](global.md#lua_type) 索引
- 返回值及类型：
  - value:any数组值(失败返回nil)
- 该方法的其他说明： 获取数组指定索引位置的值
- 具体使用案例如下：

```lua
    local value = Data.Array:GetValue(ARRAY_ID, nil, 1)
```

<a id="getindexbyvalue"></a>
## GetIndexByValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:any具体值
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 索引位置(失败返回nil)
- 该方法的其他说明： 在数组中查找指定值的索引位置，如果有多个则返回第一个
- 具体使用案例如下：

```lua
    local indexByValue = Data.Array:GetIndexByValue(ARRAY_ID, nil, 5)
```

<a id="removebyvalue"></a>
## RemoveByValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:any具体值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否删除成功
- 该方法的其他说明： 删除数组中所有匹配指定值的元素
- 具体使用案例如下：

```lua
    Data.Array:RemoveByValue(ARRAY_ID, nil, 55)
```

<a id="remove"></a>
## Remove

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - index:[**`number`**](global.md#lua_type) 索引
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否删除成功
- 该方法的其他说明： 删除数组指定索引位置的值
- 具体使用案例如下：

```lua
    local isSuccess = Data.Array:Remove(ARRAY_ID, nil, 1)
```

<a id="clear"></a>
## Clear

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否清空成功
- 该方法的其他说明： 清空数组中的所有数据
- 具体使用案例如下：

```lua
    Data.Array:Clear(ARRAY_ID)
```

<a id="sort"></a>
## Sort

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - isUp:[**`number`**](global.md#lua_type) 排序方式(SortType)[**SortType**](global.md#排序方式)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否排序成功
- 该方法的其他说明： 对数组进行排序，支持升序和降序
- 具体使用案例如下：

```lua
    -- 将数值组ARRAY_ID按升序排序

    local isSuccess = Data.Array:Sort(ARRAY_ID, nil, SortType.Up)
```

<a id="getsize"></a>
## GetSize

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 数组元素数量(失败返回0)
- 该方法的其他说明： 获取数组的元素数量
- 具体使用案例如下：

```lua
    local size = Data.Array:GetSize(ARRAY_ID)
```

<a id="getallvalue"></a>
## GetAllValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
- 返回值及类型：
  - values:[**`table`**](global.md#lua_type) 数组所有值(失败返回空表{})
- 该方法的其他说明： 获取数组中的所有元素，返回完整的数组数据
- 具体使用案例如下：

```lua
    local allValues = Data.Array:GetAllValue(ARRAY_ID)

    local allValues2 = Data.Array:GetAllValue(ARRAY_PLAYER_ID, playerId)
```

<a id="getmax"></a>
## GetMax

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 最大值(失败返回nil)
- 该方法的其他说明： 获取数组中的最大值，仅适用于数值类型数组
- 具体使用案例如下：

```lua
    local max = Data.Array:GetMax(ARRAY_ID)
```

<a id="getmin"></a>
## GetMin

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 最小值(失败返回nil)
- 该方法的其他说明： 获取数组中的最小值，仅适用于数值类型数组，其它类型的数组返回nil
- 具体使用案例如下：

```lua
    local min = Data.Array:GetMin(ARRAY_ID)
```

<a id="randomvalue"></a>
## RandomValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
- 返回值及类型：
  - value:any随机元素值(失败返回nil)
- 该方法的其他说明： 从数组中随机获取一个数值
- 具体使用案例如下：

```lua
    local randomValue = Data.Array:RandomValue(ARRAY_ID)
```

<a id="hasvalue"></a>
## HasValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:any具体值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否包含该值
- 该方法的其他说明： 检测数组中是否包含指定值
- 具体使用案例如下：

```lua
    local hasValue = Data.Array:HasValue(ARRAY_ID, nil, 5)
```

<a id="hasvaluebyno"></a>
## HasValueByNo

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - ix:[**`number`**](global.md#lua_type) 索引
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 该索引位置是否有值
- 该方法的其他说明： 检测数组指定索引位置是否有值
- 具体使用案例如下：

```lua
    local hasValueByNo = Data.Array:HasValueByNo(ARRAY_ID, nil, 1)
```

<a id="insertvalues"></a>
## InsertValues

- 参数及类型：
  - varId1:[**`string`**](global.md#lua_type) 目标数组ID
  - playerId1:[**`number`**](global.md#lua_type) 目标数组玩家uin(全局数组传nil)
  - index:[**`number`**](global.md#lua_type) 插入索引(可选，为空则添加到末尾)
  - varId2:[**`string`**](global.md#lua_type) 源数组ID
  - playerId2:[**`number`**](global.md#lua_type) 源数组玩家uin(全局数组传nil)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否插入成功
- 该方法的其他说明： 将源数组的所有元素插入到目标数组的指定索引位置，如果索引为空则添加到末尾
- 具体使用案例如下：

```lua
    -- 将玩家私有变量组ARRAY_PLAYER_ID的全部值插入到数值组ARRAY_ID中，在表最后加入

    Data.Array:InsertValues(ARRAY_ID, nil, nil, ARRAY_PLAYER_ID, playerId)
```

<a id="removebyvalues"></a>
## RemoveByValues

- 参数及类型：
  - varId1:[**`string`**](global.md#lua_type) 目标数组ID
  - playerId1:[**`number`**](global.md#lua_type) 目标数组玩家uin(全局数组传nil)
  - varId2:[**`string`**](global.md#lua_type) 源数组ID
  - playerId2:[**`number`**](global.md#lua_type) 源数组玩家uin(全局数组传nil)
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否删除成功
- 该方法的其他说明： 根据目标数组的值删除源数组中出现的相同值
- 具体使用案例如下：

```lua
    -- 将玩家私有变量组ARRAY_PLAYER_ID的全部值从数值组ARRAY_ID中删除

    Data.Array:RemoveByValues(ARRAY_ID, nil, ARRAY_PLAYER_ID, playerId)
```

<a id="getcountbyvalue"></a>
## GetCountByValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:any具体值
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 值出现的次数(失败返回0)
- 该方法的其他说明： 统计数组中指定值出现的次数
- 具体使用案例如下：

```lua
    local countByValue = Data.Array:GetCountByValue(ARRAY_ID, nil, 5)
```

<a id="increasesvalue"></a>
## IncreasesValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 数组ID
  - playerId:[**`number`**](global.md#lua_type) 玩家uin(全局数组传nil)
  - value:[**`number`**](global.md#lua_type) 增加值
  - index:[**`number`**](global.md#lua_type) 索引
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否增加成功
- 该方法的其他说明： 将数组指定索引位置的数值增加指定值，仅适用于数值类型数组，其它类型的数组返回false
- 具体使用案例如下：

```lua
    -- 将数值组的索引1位置的值增加10

    local isSuccess = Data.Array:IncreasesValue(ARRAY_ID, nil, 10, 1)
```
