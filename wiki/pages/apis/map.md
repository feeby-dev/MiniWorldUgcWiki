> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/map.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="一维表变量数据管理接口-map"></a>
# 一维表变量数据管理接口 `Map`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetValueAndCallBack(...)](#setvalueandcallback) | 回调设置KV数据 |
| 2 | [SetValueAndBlock(...)](#setvalueandblock) | 阻塞设置KV数据 |
| 3 | [RemoveValueAndCallBack(...)](#removevalueandcallback) | 回调删除KV数据 |
| 4 | [RemoveValueAndBlock(...)](#removevalueandblock) | 阻塞删除KV数据 |
| 5 | [UpdateValueAndCallback(...)](#updatevalueandcallback) | 回调更新KV数据 |
| 6 | [GetValueAndCallBack(...)](#getvalueandcallback) | 回调获取KV数据 |
| 7 | [GetValueAndBlock(...)](#getvalueandblock) | 阻塞获取KV数据 |
| 8 | [GetIndexValueAndCallback(...)](#getindexvalueandcallback) | 回调获取排行榜指定名次 |
| 9 | [GetIndexValueAndBlock(...)](#getindexvalueandblock) | 阻塞获取排行榜指定名次 |
| 10 | [GetNumValuesAndCallback(...)](#getnumvaluesandcallback) | 回调获取排行榜前N条 |
| 11 | [GetRangeValuesAndCallback(...)](#getrangevaluesandcallback) | 回调获取排行榜分数区间 |
| 12 | [SetRankValueAndBlock(...)](#setrankvalueandblock) | 阻塞设置排行榜分数 |
| 13 | [ClearData(...)](#cleardata) | 清空表数据 |
| 14 | [IncreasesRankValueAndBlock(...)](#increasesrankvalueandblock) | 阻塞增加排行榜分数 |
| 15 | [IncreasesRankValueAndCallback(...)](#increasesrankvalueandcallback) | 回调增加排行榜分数 |
| 16 | [GetRangeIndexsAndCallback(...)](#getrangeindexsandcallback) | 回调获取排行榜名次区间 |

<a id="setvalueandcallback"></a>
## SetValueAndCallBack

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 变量表或排行榜ID
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键（数字会转字符串）
  - value:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) / [**`boolean`**](global.md#lua_type) 值
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步设置KV并在完成后回调（键经校验；失败会走保护回调）
- 具体使用案例如下：

```lua
    local code1 = nil

    local function GlobalKVCallback(code, key, value)

        Chat:SendChat(table.concat({"SetValueAndCallBack code = ", tostring(code), "key = ", tostring(key), "value = ", value or ""}, " "))

        if value and type(value) == "string" then --自定义table需要自己序列化结构 反序列化需要自己处理

            value = json.decode(value) or value

        end

        print("code", code, "key", key, "value", value)

        if code == ErrorCode.OK then

            print("设置成功")

        end

        code1 = code

    end

    --不支持自定义table需要自己序列化结构 (基于性能考虑)

    local globalvalue = json.encode({score = 100, name = Actor:GetNickName(uin) or "noname"})

    local result = Data.Map:SetValueAndCallBack(GlobalKV, nil, "GlobalKV_Key1", globalvalue, GlobalKVCallback)

    print("result", result and "调用成功" or "调用失败")

    local code2 = nil

    local function GlobalRankCallback(code, key, value)

        Chat:SendChat(table.concat({"SetValueAndCallBack code = ", tostring(code), "key = ", tostring(key), "value = ", tostring(value)}, " "))

        print("code", code, "key", key, "value", value)

        if code == ErrorCode.OK then

            print("设置成功")

        end

        code2 = code

    end

    local result2 = Data.Map:SetValueAndCallBack(GlobalRank, nil, "GlobalRank_Key1", 100, GlobalRankCallback) and result

    print("result", result2 and "调用成功" or "调用失败")

    local code3 = nil

    local function UserKVCallback(code, key, value)

        Chat:SendChat(table.concat({"SetValueAndCallBack code = ", tostring(code), "key = ", tostring(key), "value = ", tostring(value)}, " "))

        if value and type(value) == "string" then

            value = json.decode(value) or value

        end

        print("code", code, "key", key, "value", value)

        if code == ErrorCode.OK then

            print("设置成功")

        end

        code3 = code

    end

    --不支持自定义table需要自己序列化结构 (基于性能考虑)

    local uservalue = json.encode({score = 100, name = Actor:GetNickName(uin) or "noname"})

    local result3 = Data.Map:SetValueAndCallBack(UserKV, uin, "UserKV_Key1", uservalue, UserKVCallback) and result

    print("result", result3 and "调用成功" or "调用失败")
```

<a id="setvalueandblock"></a>
## SetValueAndBlock

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 变量表或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
  - value:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) / [**`boolean`**](global.md#lua_type) 值
- 返回值及类型：
  - ret:bool是否已投递处理
- 该方法的其他说明： 同步路径设置KV
- 具体使用案例如下：

```lua
    --不支持自定义table需要自己序列化结构 (基于性能考虑)

    local globalvalue = json.encode({score = 200, name = Actor:GetNickName(uin)})

    local code1, curkey1, curvalue1 = Data.Map:SetValueAndBlock(GlobalKV, nil, "GlobalKV_Key2", globalvalue)

    print("code ", code1, "key ", curkey1, "value ", curvalue1)

    Chat:SendChat(table.concat({"SetValueAndBlock code = ", tostring(code1), "key = ", tostring(curkey1), "value = ", tostring(curvalue1)}, " "))

    if code1 == ErrorCode.OK then

        print("设置成功")

    end

    local code2, curkey2, curvalue2 = Data.Map:SetValueAndBlock(GlobalRank, nil, "GlobalRank_Key2", 200)

    print("code ", code2, "key ", curkey2, "value ", curvalue2)

    Chat:SendChat(table.concat({"SetValueAndBlock code = ", tostring(code2), "key = ", tostring(curkey2), "value = ", tostring(curvalue2)}, " "))

    if code2 == ErrorCode.OK then

        print("设置成功")

    end

    --不支持自定义table需要自己序列化结构 (基于性能考虑)

    local uservalue = json.encode({score = 200, name = Actor:GetNickName(uin)})

    local code3, curkey3, curvalue3 = Data.Map:SetValueAndBlock(UserKV, uin, "UserKV_Key2", uservalue)

    print("code ", code3, "key ", curkey3, "value ", curvalue3)

    Chat:SendChat(table.concat({"SetValueAndBlock code = ", tostring(code3), "key = ", tostring(curkey3), "value = ", tostring(curvalue3)}, " "))

    if code3 == ErrorCode.OK then

        print("设置成功")

    end
```

<a id="removevalueandcallback"></a>
## RemoveValueAndCallBack

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 变量表或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步删除指定键并在完成后回调
- 具体使用案例如下：

```lua
    local code1 = nil

    local function GlobalKVCallback(code, key)

        Chat:SendChat(table.concat({"RemoveValueAndCallBack code = ", tostring(code), "key = ", tostring(key)}, " "))

        print("code", code, "key", key)

        if code == ErrorCode.OK then

            print("设置成功")

        end

        code1 = code

    end

    local result = Data.Map:RemoveValueAndCallBack(GlobalKV, nil, "GlobalKV_Key1", GlobalKVCallback)

    if result then

        print("调用成功")

    end

    local code2 = nil

    local function GlobalRankCallback(code, key)

        Chat:SendChat(table.concat({"RemoveValueAndCallBack code = ", tostring(code), "key = ", tostring(key)}, " "))

        print("code", code, "key", key)

        if code == ErrorCode.OK then

            print("设置成功")

        end

        code2 = code

    end

    local result2 = Data.Map:RemoveValueAndCallBack(GlobalRank, nil, "GlobalRank_Key1", GlobalRankCallback)

    local code3 = nil

    local function UserKVCallback(code, key)

        Chat:SendChat(table.concat({"RemoveValueAndCallBack code = ", tostring(code), "key = ", tostring(key)}, " "))

        print("code", code, "key", key)

        if code == ErrorCode.OK then

            print("设置成功")

        end

        code3 = code

    end

    local result3 = Data.Map:RemoveValueAndCallBack(UserKV, uin, "UserKV_Key1", UserKVCallback)
```

<a id="removevalueandblock"></a>
## RemoveValueAndBlock

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 变量表或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
- 返回值及类型：
  - ret:bool是否已投递处理
- 该方法的其他说明： 同步路径删除指定键
- 具体使用案例如下：

```lua
    local code1, curkey1 = Data.Map:RemoveValueAndBlock(GlobalKV, nil, "GlobalKV_Key2")

    Chat:SendChat(table.concat({"RemoveValueAndBlock code = ", tostring(code1), "key = ", tostring(curkey1)}, " "))

    print("code ", code1, "key ", curkey1)

    if code1 == 0 then

        print("设置成功")

    end

    local code2, curkey2 = Data.Map:RemoveValueAndBlock(GlobalRank, nil, "GlobalRank_Key2")

    Chat:SendChat(table.concat({"RemoveValueAndBlock code = ", tostring(code2), "key = ", tostring(curkey2)}, " "))

    print("code ", code2, "key ", curkey2)

    if code2 == 0 then

        print("设置成功")

    end

    local code3, curkey3 = Data.Map:RemoveValueAndBlock(UserKV, uin, "UserKV_Key2")

    Chat:SendChat(table.concat({"RemoveValueAndBlock code = ", tostring(code3), "key = ", tostring(curkey3)}, " "))

    print("code ", code3, "key ", curkey3)

    if code3 == 0 then

        print("设置成功")

    end
```

<a id="updatevalueandcallback"></a>
## UpdateValueAndCallback

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 变量表ID
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步触发KV值更新逻辑（全局云KV可用；由底层在回调中带回新值）
- 具体使用案例如下：

```lua
    local function GlobalKVCallback(code, key, value)

        callbackCode = code

        Chat:SendChat(table.concat({"UpdateValueAndCallback code = ", tostring(code), "key = ", tostring(key), "value = ", tostring(value)}, " "))

        value = (value and value ~= "" and json.decode(value)) or value

        print("code", code, "key", key, "value", value)

        if code == ErrorCode.KV_UPDATE_SET then  -- 需要返回更新设置的最终值

            value = value or {}

            value.updatevalue = 999

            return json.encode(value) -- 需要返回更新设置的最终值 并且序列化结构

        elseif code == ErrorCode.KV_UPDATE_GET then

            print("获取到的当前最新的值:", value)

        elseif code == ErrorCode.OK then

            print("更新完成")

        else

            print("更新失败")

        end

    end

    local result = Data.Map:UpdateValueAndCallback(GlobalKV, nil, "GlobalKV_Key2", GlobalKVCallback)

    if result then

        print("调用成功")

    else

        print("调用失败")

    end
```

<a id="getvalueandcallback"></a>
## GetValueAndCallBack

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 变量表或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步读取某键的值并在回调中返回
- 具体使用案例如下：

```lua
    local function GlobalKVCallback(code, key, value)

        Chat:SendChat(table.concat({"GetValueAndCallBack code = ", tostring(code), "key = ", tostring(key), "value = ", tostring(value)}, " "))

        value = json.decode(value) or value

        print("code", code, "key", key, "value", value)

        if code == ErrorCode.OK then

            print("获取成功")

            v1 = value

        elseif code == ErrorCode.KV_OP_NO_VAL then

            print("数据不存在")

        else

            print("获取失败")

        end

    end

    local result = Data.Map:GetValueAndCallBack(GlobalKV, nil, "GlobalKV_Key1", GlobalKVCallback)

    local function GlobalRankCallback(code, key, value, index, ascending, extendinfo)

        Chat:SendChat(table.concat({"GetValueAndCallBack code = ", tostring(code), "key = ", tostring(key), "value = ", tostring(value), "index", index, "ascending", tostring(ascending), "extendinfo", tostring(extendinfo) or ""}, " "))

        print("code", code, "key", key, "value", value, "index", index, "ascending", ascending, "extendinfo", extendinfo)

        if code == ErrorCode.OK then

            print("获取成功")

            v2 = value

        elseif code == ErrorCode.KV_OP_NO_VAL then

            print("数据不存在")

        else

            print("获取失败")

        end

    end

    local result2 = Data.Map:GetValueAndCallBack(GlobalRank, nil, "GlobalRank_Key1", GlobalRankCallback)

    local function UserKVCallback(code, key, value)

        Chat:SendChat(table.concat({"GetValueAndCallBack code = ", tostring(code), "key = ", tostring(key), "value = ", tostring(value)}, " "))

        value = json.decode(value) or value

        print("code", code, "key", key, "value", value)

        if code == ErrorCode.OK then

            print("获取成功")

            v3 = value

        elseif code == ErrorCode.KV_OP_NO_VAL then

            print("数据不存在")

        else

            print("获取失败")

        end

    end

    local result3 = Data.Map:GetValueAndCallBack(UserKV, uin, "UserKV_Key1", UserKVCallback)
```

<a id="getvalueandblock"></a>
## GetValueAndBlock

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 变量表或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
- 返回值及类型：
  - ret:bool是否已投递处理
- 该方法的其他说明： 同步路径读取某键
- 具体使用案例如下：

```lua
    local code1, curkey1, curvalue1 = Data.Map:GetValueAndBlock(GlobalKV, nil, "GlobalKV_Key2")

    print("code", code1, "key", curkey1, "value", curvalue1)

    Chat:SendChat(table.concat({"GetValueAndBlock code = ", tostring(code1), "key = ", tostring(curkey1), "value = ", tostring(curvalue1)}, " "))

    curvalue1 = json.decode(curvalue1) or curvalue1

    if code1 == ErrorCode.OK then

        print("获取成功")

    elseif code1 == ErrorCode.KV_OP_NO_VAL then

        print("数据不存在")

    else

        print("获取失败")

    end

    local code2, curkey2, curvalue2, index, ascending, extendinfo = Data.Map:GetValueAndBlock(GlobalRank, nil, "GlobalRank_Key2")

    Chat:SendChat(table.concat({"GetValueAndBlock code = ", tostring(code2), "key = ", tostring(curkey2), "value = ", tostring(curvalue2), "index =", tostring(index), "ascending =", tostring(ascending), "extendinfo =", tostring(extendinfo) or ""}, " "))

    curvalue2 = json.decode(curvalue2) or curvalue2

    extendinfo = extendinfo ~= "" and json.decode(extendinfo) or extendinfo

    if code2 == ErrorCode.OK then

        print("code", code2, "key", curkey2, "value", curvalue2, "index", index, "ascending", ascending, "extendinfo", extendinfo)

    elseif code2 == ErrorCode.KV_OP_NO_VAL then

        print("数据不存在")

    else

        print("获取失败")

    end

    local code3, curkey3, curvalue3 = Data.Map:GetValueAndBlock(UserKV, uin, "UserKV_Key2")

    Chat:SendChat(table.concat({"GetValueAndBlock code = ", tostring(code3), "key = ", tostring(curkey3), "value = ", tostring(curvalue3)}, " "))

    curvalue3 = json.decode(curvalue3) or curvalue3

    if code3 == ErrorCode.OK then

        print("code", code3, "key", curkey3, "value", curvalue3)

    elseif code3 == ErrorCode.KV_OP_NO_VAL then

        print("数据不存在")

    else

        print("获取失败")

    end
```

<a id="getindexvalueandcallback"></a>
## GetIndexValueAndCallback

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - index:[**`number`**](global.md#lua_type) 名次索引
  - ascending:bool是否升序
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步按排名索引取排行榜项（升序/降序）
- 具体使用案例如下：

```lua
    local function GlobalRankCallback(code, key, value, index, ascending, extendinfo)

        Chat:SendChat(table.concat({"GetIndexValueAndCallback code = ", tostring(code), "key = ", tostring(key), "value = ", tostring(value), "index =", tostring(index), "ascending =", tostring(ascending), "extendinfo =", json.encode(extendinfo) or tostring(extendinfo)}, " "))

        print("code", code, "key", key, "value", value, "index", index, "ascending", ascending, "extendinfo", extendinfo)

        if code == ErrorCode.OK then

            print("获取成功")

        else

            print("获取失败")

        end

    end

    local result = Data.Map:GetIndexValueAndCallback(GlobalRank, nil, 1, false, GlobalRankCallback)

    if result then

        print("调用成功")

    end
```

<a id="getindexvalueandblock"></a>
## GetIndexValueAndBlock

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - index:[**`number`**](global.md#lua_type) 名次索引
  - ascending:bool是否升序
- 返回值及类型：
  - ret:bool是否已投递处理
- 该方法的其他说明： 同步路径按排名索引取排行榜项
- 具体使用案例如下：

```lua
    local code1, curkey1, curvalue1, index, ascending, extendinfo = Data.Map:GetIndexValueAndBlock(GlobalRank, nil, 1, true)

    Chat:SendChat(table.concat({"GetIndexValueAndBlock code = ", tostring(code1), "key = ", tostring(curkey1), "value = ", tostring(curvalue1), "index =", tostring(index), "ascending =", tostring(ascending), "extendinfo =", json.encode(extendinfo) or tostring(extendinfo)}, " "))

    print("code", code1, "key", curkey1, "value", curvalue1, "index", index, "ascending", ascending, "extendinfo", extendinfo)

    if code1 == ErrorCode.OK then

        print("获取成功")

    else

        print("获取失败")

    end
```

<a id="getnumvaluesandcallback"></a>
## GetNumValuesAndCallback

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - num:[**`number`**](global.md#lua_type) 条数
  - ascending:bool是否升序
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步取排行榜前N条
- 具体使用案例如下：

```lua
    local function GlobalRankCallback(code, num, ascending, datas)

        Chat:SendChat(table.concat({"GetNumValuesAndCallback code = ", tostring(code), "num =", tostring(num), "ascending =", tostring(ascending), "datas =", json.encode(datas) or tostring(datas)}, " "))

        print("code", code, "num", num, "ascending", ascending, datas)

        if code == ErrorCode.OK then

            for i = 1, #datas do

                print("key", datas[i].k, "value", datas[i].v, "extendinfo", datas[i].info and json.encode(datas[i].info) or "")

            end

            print("获取成功")

        else

            print("获取失败")

        end

    end

    local result = Data.Map:GetNumValuesAndCallback(GlobalRank, nil, 20, false, GlobalRankCallback)
```

<a id="getrangevaluesandcallback"></a>
## GetRangeValuesAndCallback

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - min:[**`number`**](global.md#lua_type) 最小分数
  - max:[**`number`**](global.md#lua_type) 最大分数
  - ascending:bool是否升序
  - pagesize:[**`number`**](global.md#lua_type) 单页条数
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步按分数区间分页拉取排行榜数据
- 具体使用案例如下：

```lua
    local function GlobalRankCallback(code, min, max, ascending, datas)

        Chat:SendChat(table.concat({"GetRangeValuesAndCallback code = ", tostring(code), "min =", tostring(min), "max =", tostring(max), "ascending =", tostring(ascending), "datas =", json.encode(datas) or tostring(datas)}, " "))

        print("code", code, "min", min, "max", max, "ascending", ascending, datas)

        if code == ErrorCode.OK then

            for i = 1, #datas do

                print("key", datas[i].k, "value", datas[i].v, "extendinfo", datas[i].info and json.encode(datas[i].info) or "")

            end

            print("获取成功")

        else

            print("获取失败")

        end

    end

    local result = Data.Map:GetRangeValuesAndCallback(GlobalRank, nil, 1, 1000, true, 50, GlobalRankCallback)
```

<a id="setrankvalueandblock"></a>
## SetRankValueAndBlock

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
  - value:[**`number`**](global.md#lua_type) 分数
  - extendvalue:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) / [**`boolean`**](global.md#lua_type) / nil 扩展信息（仅更新不删，删请用Remove接口）
- 返回值及类型：
  - ret:bool是否已投递处理
- 该方法的其他说明： 同步路径写入排行榜分数与扩展字段
- 具体使用案例如下：

```lua
    local uin = Player:GetHostUin()

    local extendinfo = {

        uin = uin,

        name = Actor:GetNickName(uin),

        icon = CustomUI:GetRoleIcon(uin),

    }

    extendinfo = json.encode(extendinfo)

    local code, key, curvalue = Data.Map:SetRankValueAndBlock(GlobalRank, nil, "GlobalRank_Key3", 200, extendinfo)

    Chat:SendChat(table.concat({"SetRankValueAndBlock code = ", tostring(code), "key = ", tostring(key), "curvalue = ", json.encode(curvalue) or tostring(curvalue)}, " "))

    print("code", code, "key", key, "curvalue", curvalue)

    if code == ErrorCode.OK then

        print("调用成功")

    end
```

<a id="cleardata"></a>
## ClearData

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 变量表或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
- 返回值及类型：
  - ret:bool / nil 是否成功
- 该方法的其他说明： 清空整张KV表或排行榜数据
- 具体使用案例如下：

```lua
    local result = Data.Map:ClearData(GlobalKV, nil)

    Chat:SendChat(table.concat({"ClearData result = ", tostring(result)}, " "))

    if result then

        print("清理成功")

    end

    result = Data.Map:ClearData(GlobalRank, nil) and result

    Chat:SendChat(table.concat({"ClearData result = ", tostring(result)}, " "))

    if result then

        print("清理成功")

    end

    result = Data.Map:ClearData(UserKV, uin) and result

    Chat:SendChat(table.concat({"ClearData result = ", tostring(result)}, " "))

    if result then

        print("清理成功")

    end
```

<a id="increasesrankvalueandblock"></a>
## IncreasesRankValueAndBlock

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
  - value:[**`number`**](global.md#lua_type) 增量
  - extendvalue:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) / [**`boolean`**](global.md#lua_type) / nil 扩展信息
- 返回值及类型：
  - ret:bool是否已投递处理
- 该方法的其他说明： 同步路径对排行榜分数做增量累加
- 具体使用案例如下：

```lua
    local extendinfo = {

        uin = uin,

        name = Actor:GetNickName(uin),

        icon = CustomUI:GetRoleIcon(uin),

    }

    extendinfo = json.encode(extendinfo)

    local code, key = Data.Map:IncreasesRankValueAndBlock(GlobalRank, nil, "GlobalRank_Key2", 2, extendinfo)

    print("key", key)

    Chat:SendChat(table.concat({"IncreasesRankValueAndBlock code = ", tostring(code), "key = ", tostring(key)}, " "))

    if code == ErrorCode.OK then

        print("增加成功", key)

    else

        print("增加失败", key)

    end
```

<a id="increasesrankvalueandcallback"></a>
## IncreasesRankValueAndCallback

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - key:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 键
  - value:[**`number`**](global.md#lua_type) 增量
  - extendvalue:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) / [**`boolean`**](global.md#lua_type) / nil 扩展信息
  - call_back:function完成回调
- 返回值及类型：
  - ret:bool是否已投递处理
- 该方法的其他说明： 异步对排行榜分数做增量累加
- 具体使用案例如下：

```lua
    local result = true

    local function GlobalRankCallback(code, key)

        Chat:SendChat(table.concat({"IncreasesRankValueAndCallback code = ", tostring(code), "key = ", tostring(key)}, " "))

        print("code", code, "key", key)

        if code == ErrorCode.OK then

            print("增加成功")

        else

            print("增加失败")

        end

    end

    local extendinfo = {

        uin = uin,

        name = Actor:GetNickName(uin),

        icon = CustomUI:GetRoleIcon(uin),

    }

    extendinfo = json.encode(extendinfo)

    result = Data.Map:IncreasesRankValueAndCallback(GlobalRank, nil, "GlobalRank_Key1", 2, extendinfo, GlobalRankCallback) and result

    print("result", result and "调用成功" or "调用失败")
```

<a id="getrangeindexsandcallback"></a>
## GetRangeIndexsAndCallback

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) / userdata 排行榜变量或临时Map
  - playerId:[**`number`**](global.md#lua_type) 玩家Uin
  - min:[**`number`**](global.md#lua_type) 最前名次
  - max:[**`number`**](global.md#lua_type) 最后名次
  - ascending:bool是否升序
  - callback:function完成回调
- 返回值及类型：
  - ret:bool是否成功发起调用
- 该方法的其他说明： 异步按名次区间拉取排行榜数据
- 具体使用案例如下：

```lua
    local function GlobalRankCallback(code, min, max, ascending, datas)

        Chat:SendChat(table.concat({"GetRangeIndexsAndCallback code = ", tostring(code), "min =", tostring(min), "max =", tostring(max), "ascending =", tostring(ascending), "datas =", json.encode(datas) or tostring(datas)}, " "))

        print("code", code, "min", min, "max", max, "ascending", ascending, datas)

        if code == ErrorCode.OK then

            for i = 1, #datas do

                print("key", datas[i].k, "value", datas[i].v, "extendinfo", datas[i].info and json.encode(datas[i].info) or "")

            end

            print("获取成功")

        else

            print("获取失败")

        end

    end

    local result = Data.Map:GetRangeIndexsAndCallback(GlobalRank, nil, 1, 3, true, GlobalRankCallback)
```
