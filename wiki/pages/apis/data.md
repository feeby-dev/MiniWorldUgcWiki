> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/data.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="普通变量数据管理接口-data"></a>
# 普通变量数据管理接口 `Data`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetValue(...)](#setvalue) | 设置变量值 |
| 2 | [GetValue(...)](#getvalue) | 获取变量值 |
| 3 | [IncreasesValue(...)](#increasesvalue) | 数值变量增加值 |

<a id="setvalue"></a>
## SetValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 变量ID
  - playerId:[**`number`**](global.md#lua_type) 玩家ID(全局变量传nil)
  - value:any设置的值
- 返回值及类型：
  - bool:[**`boolean`**](global.md#lua_type) 是否设置成功
- 该方法的其他说明： 设置指定变量的值（支持全局变量或玩家变量）
- 具体使用案例如下：

```lua
    local result1 = Data:SetValue(varId, nil, 100)

    local result2 = Data:SetValue(playerVarId, playerid, 120)
```

<a id="getvalue"></a>
## GetValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 变量ID
  - playerId:[**`number`**](global.md#lua_type) 玩家ID(全局变量传nil)
- 返回值及类型：
  - value:any变量值；失败或无值返回nil
- 该方法的其他说明： 获取指定变量的值（支持全局变量或玩家变量）
- 具体使用案例如下：

```lua
    local value = Data:GetValue(varId)

    local valuePlayer = Data:GetValue(playerVarId, playerid)
```

<a id="increasesvalue"></a>
## IncreasesValue

- 参数及类型：
  - varId:[**`string`**](global.md#lua_type) 变量ID
  - playerId:[**`number`**](global.md#lua_type) 玩家ID(全局变量传nil)
  - value:[**`number`**](global.md#lua_type) 增加的量
- 返回值及类型：
  - num:[**`number`**](global.md#lua_type) 增加后的值；参数错误返回nil
- 该方法的其他说明： 对数值变量增加指定增量
- 具体使用案例如下：

```lua
    local isSuccess = Data:IncreasesValue(varId, nil, 1)

    local isSuccess2 = Data:IncreasesValue(playerVarId, playerid, 1)
```
