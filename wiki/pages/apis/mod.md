> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/mod.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="资源模块管理接口-mod"></a>
# 资源模块管理接口 `Mod`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [GetCfgIdByAssetId(...)](#getcfgidbyassetid) | 通过资源id获取defid |

<a id="getcfgidbyassetid"></a>
## GetCfgIdByAssetId

- 参数及类型：
  - assetId:[**`string`**](global.md#lua_type) 资源id
- 返回值及类型：
  - cfgId:[**`number`**](global.md#lua_type) defid
- 该方法的主要作用： 通过资源id获取defid
- 具体使用案例如下：

```lua
        local result = Mod:GetCfgIdByAssetId("r2_7485931052202679286_22924")
```
