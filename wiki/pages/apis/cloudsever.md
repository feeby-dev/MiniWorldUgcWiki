> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/cloudsever.html>（抓取于 2026-12-23）
> 可见性：官网正文链接可达（未列入侧栏）

<a id="云服模块管理接口-cloudsever"></a>
# 云服模块管理接口 `CloudSever`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetDataListBykey(...)](#setdatalistbykey) | 设置表中指定键的值 |
| 2 | [GetDataListByKey(...)](#getdatalistbykey) | 获取表中指定键的值 |
| 3 | [GetRoomID(...)](#getroomid) | 获取当前云服房间ID |

<a id="setdatalistbykey"></a>
## SetDataListBykey

- 参数及类型： libvarid:string:表变量设计名,key:string:获取的键值,value:Any:任意值(number,string,table)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 成功(true)
- 该方法的主要作用： 设置表中指定键的值
- 具体使用案例如下：

```lua
        --建议使用Data.Map.XXX

        local result = CloudSever:SetDataListBykey(libvarid, key, "autotest_value")
```

<a id="getdatalistbykey"></a>
## GetDataListByKey

- 参数及类型： libvarid:string:表变量设计名,key:string:获取的键值,callback:function:更新回调(function(code/错误码...)0成功1失败2数据不存在)
- 返回值及类型：
  - ret:[**`boolean`**](global.md#lua_type) 成功(true)
- 该方法的主要作用： 获取表中指定键的值
- 具体使用案例如下：

```lua
        --建议使用Data.Map.XXX

        local result = CloudSever:GetDataListByKey(libvarid, "num", function(code, key, value)

            callbackCode = code

            print("读取云表", code, key, value)

        end)
```

<a id="getroomid"></a>
## GetRoomID

- 参数及类型： 无
- 返回值及类型： ret:boolean:成功(true),roomid:string:房间ID
- 该方法的主要作用： 获取当前云服房间ID
- 具体使用案例如下：

```lua
    -- 仅云服生效

    local roomID = CloudSever:GetRoomID()

    print("房间ID：" .. tostring(roomID))
```
