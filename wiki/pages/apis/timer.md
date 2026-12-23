> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/timer.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="计时器模块管理接口-timer"></a>
# 计时器模块管理接口 `Timer`

> **注意：【计时器组】变量使用说明参考：**
> [**`【计时器组】变量如何使用`**](../quickin/questions.md#_10-【计时器组】变量如何使用)

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [IsExist(...)](#isexist) | 计时器是否存在 |
| 2 | [CreateTimer(...)](#createtimer) | 创建计时器 |
| 3 | [DeleteTimer(...)](#deletetimer) | 删除计时器 |
| 4 | [StartBackwardTimer(...)](#startbackwardtimer) | 开始倒计时 |
| 5 | [StartForwardTimer(...)](#startforwardtimer) | 开始正向计时 |
| 6 | [PauseTimer(...)](#pausetimer) | 暂停计时器 |
| 7 | [ResumeTimer(...)](#resumetimer) | 恢复计时器 |
| 8 | [StopTimer(...)](#stoptimer) | 停止计时器 |
| 9 | [ChangeTimerTime(...)](#changetimertime) | 设置计时器时间 |
| 10 | [GetTimerTime(...)](#gettimertime) | 获取计时器时间 |
| 11 | [ShowTimerWnd(...)](#showtimerwnd) | 显示计时器窗口 |
| 12 | [HideTimerWnd(...)](#hidetimerwnd) | 隐藏计时器窗口 |

<a id="isexist"></a>
## IsExist

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否存在
- 该方法的其他说明： 判断计时器ID是否存在
- 具体使用案例如下：

```lua
    local result = Timer:IsExist(timerId)
```

<a id="createtimer"></a>
## CreateTimer

- 参数及类型：
  - name:[**`string`**](global.md#lua_type) 计时器名称
- 返回值及类型：
  - timerid:[**`number`**](global.md#lua_type) / nil 计时器ID
- 该方法的其他说明： 创建一个计时器并返回ID
- 具体使用案例如下：

```lua
    local timerId = Timer:CreateTimer("计时器01")
```

<a id="deletetimer"></a>
## DeleteTimer

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 删除一个计时器
- 具体使用案例如下：

```lua
    local deleteSuccess = Timer:DeleteTimer(_timerId)
```

<a id="startbackwardtimer"></a>
## StartBackwardTimer

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
  - interval:[**`number`**](global.md#lua_type) 起始秒数
  - repeated:bool / nil 是否循环
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 启动倒计时（从 interval 开始往下走）
- 具体使用案例如下：

```lua
    local result = Timer:StartBackwardTimer(timerId, 10, false)
```

<a id="startforwardtimer"></a>
## StartForwardTimer

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 启动正向计时（从0往上走）
- 具体使用案例如下：

```lua
    local result = Timer:StartForwardTimer(timerId)
```

<a id="pausetimer"></a>
## PauseTimer

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 暂停一个正在运行的计时器
- 具体使用案例如下：

```lua
    local result = Timer:PauseTimer(timerId)
```

<a id="resumetimer"></a>
## ResumeTimer

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 恢复一个已暂停的计时器
- 具体使用案例如下：

```lua
    local result = Timer:ResumeTimer(timerId)
```

<a id="stoptimer"></a>
## StopTimer

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 停止一个正在运行的计时器
- 具体使用案例如下：

```lua
    local result = Timer:StopTimer(timerId)
```

<a id="changetimertime"></a>
## ChangeTimerTime

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
  - curtime:[**`number`**](global.md#lua_type) 当前秒数
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 把计时器当前时间改成指定秒数
- 具体使用案例如下：

```lua
    local result = Timer:ChangeTimerTime(timerId, 1)
```

<a id="gettimertime"></a>
## GetTimerTime

- 参数及类型：
  - id:[**`number`**](global.md#lua_type) 计时器ID
- 返回值及类型：
  - runtime:[**`number`**](global.md#lua_type) / nil 当前秒数
- 该方法的其他说明： 获取计时器当前时间（正向/倒计时都适用）
- 具体使用案例如下：

```lua
    local result = Timer:GetTimerTime(timerId)
```

<a id="showtimerwnd"></a>
## ShowTimerWnd

- 参数及类型：
  - playerids:[**`number`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 玩家Uin或Uin数组
  - timerid:[**`number`**](global.md#lua_type) 计时器ID
  - title:[**`string`**](global.md#lua_type) / nil 标题
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 给指定玩家显示计时器窗口（已显示则替换）
- 具体使用案例如下：

```lua
    local showSuccess = Timer:ShowTimerWnd(playerId, _timerId, "计时器标题")
```

<a id="hidetimerwnd"></a>
## HideTimerWnd

- 参数及类型：
  - playerids:[**`number`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 玩家Uin或Uin数组
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否成功
- 该方法的其他说明： 隐藏指定玩家的计时器窗口
- 具体使用案例如下：

```lua
    local hideSuccess = Timer:HideTimerWnd(playerId)
```
