> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/planet.html>（抓取于 2026-12-23）
> 可见性：🔒 隐藏页面：未发现从官网公开入口可达的链接，接口可用性需自行验证

<a id="planet管理接口-planet"></a>
# Planet管理接口 `Planet`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [ReleasePreloadedPlanet(...)](#releasepreloadedplanet) | 释放预加载星球区块 |
| 2 | [CreatePlanet(...)](#createplanet) | 创建星球 |
| 3 | [PreloadPlanet(...)](#preloadplanet) | 预加载星球区块 |
| 4 | [TeleportToPlanet(...)](#teleporttoplanet) | 传送到星球 |

<a id="releasepreloadedplanet"></a>
## ReleasePreloadedPlanet

- 参数及类型：
  - mapId:[**`number`**](global.md#lua_type) 星球mapId
  - pos:[**`table`**](global.md#lua_type) 方块坐标{x,z,y=nil}
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 是否释放成功
- 该方法的其他说明： 释放通过 CreatePlanet/PreloadPlanet 登记的指定星球 chunk 保活；不会销毁星球 world
- 具体使用案例如下：

```lua
    local result = Planet:ReleasePreloadedPlanet(mapId, PRELOAD_POS)
```

<a id="createplanet"></a>
## CreatePlanet

- 参数及类型：
  - prefabId:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 星球预制资源ID或星球配置ID
  - pos:[**`table`**](global.md#lua_type) / nil 需要保活的方块坐标{x,z,y=nil}
  - ttlSec:[**`number`**](global.md#lua_type) / nil 保活秒数，nil表示直到ReleasePreloadedPlanet手动释放
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) 1成功，负数失败
  - mapId:[**`number`**](global.md#lua_type) / nil 星球mapId
- 该方法的其他说明： 创建或获取一个预制星球；传入 pos 时会额外保活该位置所在 chunk
- 具体使用案例如下：

```lua
    local result, mapId = Planet:CreatePlanet(PLANET_CFG_ID)
```

<a id="preloadplanet"></a>
## PreloadPlanet

- 参数及类型：
  - prefabId:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 星球预制资源ID或星球配置ID
  - pos:[**`table`**](global.md#lua_type) 方块坐标{x,z,y=nil}
  - ttlSec:[**`number`**](global.md#lua_type) / nil 保活秒数，nil表示直到ReleasePreloadedPlanet手动释放
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) 1成功，负数失败
  - mapId:[**`number`**](global.md#lua_type) / nil 星球mapId
- 该方法的其他说明： 创建或获取一个预制星球，并同步加载、保活指定位置所在 chunk
- 具体使用案例如下：

```lua
    local result, mapId = Planet:PreloadPlanet(PLANET_CFG_ID, PRELOAD_POS)
```

<a id="teleporttoplanet"></a>
## TeleportToPlanet

- 参数及类型：
  - uin:[**`number`**](global.md#lua_type) / [**`table`**](global.md#lua_type) 玩家uin或uin数组
  - prefabId:[**`string`**](global.md#lua_type) / [**`number`**](global.md#lua_type) 星球预制资源ID或星球配置ID
  - pos:[**`table`**](global.md#lua_type) / nil 目标方块坐标{x,y,z}，nil表示使用目标星球默认 portal/入口点
- 返回值及类型：
  - ret:[**`number`**](global.md#lua_type) 1成功，负数失败
  - mapId:[**`number`**](global.md#lua_type) / nil 星球mapId。任一玩家传送失败会返回失败，已成功传送的玩家不会回滚
- 该方法的其他说明： 将一个玩家或多个玩家传送到预制星球；未传 pos 时使用引擎默认跨 World 传送入口
- 具体使用案例如下：

```lua
    local result, mapId = Planet:TeleportToPlanet(playerId, PLANET_CFG_ID)
```
