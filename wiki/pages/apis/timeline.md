> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/timeline.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="剧情动画模块管理接口-timeline"></a>
# 剧情动画模块管理接口 `Timeline`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [PlayForAll(...)](#playforall) | 对所有玩家播放Timeline |
| 2 | [PlayForPlayer(...)](#playforplayer) | 对指定玩家播放Timeline |
| 3 | [Pause(...)](#pause) | 暂停指定玩家的Timeline播放 |
| 4 | [Resume(...)](#resume) | 恢复指定玩家的Timeline播放 |
| 5 | [SkipForPlayer(...)](#skipforplayer) | 跳过指定玩家当前正在播放的Timeline |
| 6 | [GetPlayerState(...)](#getplayerstate) | 获取玩家Timeline播放状态 |
| 7 | [IsAllFinished(...)](#isallfinished) | 检查所有玩家是否都已播放完成指定Timeline |

<a id="playforall"></a>
## PlayForAll

- 参数及类型：
  - timelineId:[**`string`**](global.md#lua_type) Timeline 资源id
  - refKind:[**`number`**](global.md#lua_type) 播放参考 0使用默认/1指定位置与旋转/2指定玩家
  - anchorPos:[**`table`**](global.md#lua_type) 锚点位置cm(kind=1/2)
  - anchorYaw:[**`number`**](global.md#lua_type) 锚点朝向度(kind=1/2)
- 返回值及类型：
  - code:[**`number`**](global.md#lua_type) C++ 返回(参考系错位为负 TIMELINE_PLAY_REJECT_*，否则 0)
- 该方法的主要作用： 对所有玩家播放Timeline
- 具体使用案例如下：

```lua
        local result = Timeline:PlayForAll(timelineId)
```

<a id="playforplayer"></a>
## PlayForPlayer

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家UIN
  - timelineId:[**`string`**](global.md#lua_type) Timeline 资源id
  - reverse:[**`boolean`**](global.md#lua_type) 是否反向播放
  - playToEnd:[**`boolean`**](global.md#lua_type) 是否播放到结尾
  - refKind:[**`number`**](global.md#lua_type) 播放参考 0使用默认/1指定位置与旋转/2指定玩家
  - anchorPos:[**`table`**](global.md#lua_type) 锚点位置cm(kind=1/2)
  - anchorYaw:[**`number`**](global.md#lua_type) 锚点朝向度(kind=1/2)
- 返回值及类型：
  - code:[**`number`**](global.md#lua_type) C++ 返回(参考系错位为负 TIMELINE_PLAY_REJECT_*，否则 0)
- 该方法的主要作用： 对指定玩家播放Timeline
- 具体使用案例如下：

```lua
    local playResult = Timeline:PlayForPlayer(playerId, timelineId, false, false)
```

<a id="pause"></a>
## Pause

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家UIN
  - timelineId:[**`string`**](global.md#lua_type) Timeline 资源id
- 返回值及类型：
  - code:[**`boolean`**](global.md#lua_type) 成功(true)
- 该方法的主要作用： 暂停指定玩家的Timeline播放
- 具体使用案例如下：

```lua
    local pauseResult = Timeline:Pause(playerId, timelineId)
```

<a id="resume"></a>
## Resume

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家UIN
  - timelineId:[**`string`**](global.md#lua_type) Timeline 资源id
- 返回值及类型：
  - code:[**`boolean`**](global.md#lua_type) 成功(true)
- 该方法的主要作用： 恢复指定玩家的Timeline播放
- 具体使用案例如下：

```lua
    local resumeResult = Timeline:Resume(playerId, timelineId)
```

<a id="skipforplayer"></a>
## SkipForPlayer

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家UIN
- 返回值及类型：
  - code:[**`boolean`**](global.md#lua_type) 成功(true)
- 该方法的主要作用： 跳过指定玩家当前正在播放的Timeline
- 具体使用案例如下：

```lua
    local skipResult = Timeline:SkipForPlayer(playerId)
```

<a id="getplayerstate"></a>
## GetPlayerState

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) 玩家UIN
  - timelineId:[**`string`**](global.md#lua_type) Timeline 资源id
- 返回值及类型：
  - state:[**`number`**](global.md#lua_type) 播放状态(0空闲 1播放中 2暂停)
- 该方法的主要作用： 获取玩家Timeline播放状态
- 具体使用案例如下：

```lua
    local playingState = Timeline:GetPlayerState(playerId, timelineId)
```

<a id="isallfinished"></a>
## IsAllFinished

- 参数及类型：
  - timelineId:[**`string`**](global.md#lua_type) Timeline 资源 id
- 返回值及类型：
  - code:[**`boolean`**](global.md#lua_type) 全部完成(true)
- 该方法的主要作用： 检查所有玩家是否都已播放完成指定Timeline
- 具体使用案例如下：

```lua
        local allFinished = Timeline:IsAllFinished(timelineId)
```
