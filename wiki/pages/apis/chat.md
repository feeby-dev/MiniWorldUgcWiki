> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/chat.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="消息模块管理接口-chat"></a>
# 消息模块管理接口 `Chat`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SendSystemMsg(...)](#sendsystemmsg) | 发送系统消息 |

<a id="sendsystemmsg"></a>
## SendSystemMsg

- 参数及类型：
  - content:[**`string`**](global.md#lua_type) 消息
  - playerID:[**`number`**](global.md#lua_type) 玩家ID 0表示发给所有玩家
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 成功(true)
- 该方法的主要作用： 发送系统消息
- 具体使用案例如下：

```lua
    local result = Chat:SendSystemMsg(message, playerId)
```
