> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/introduction/globalfunc.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="全局函数"></a>
# 全局函数

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [json.decode(...)](#json-decode) | json格式字符串转换table数据 |
| 2 | [json.encode(...)](#json-encode) | table数据转换json格式字符串 |
| 3 | [GetWorld()](#getworld) | 获取当前世界对象 |
| 4 | [print(...)](#print) | 打印信息 |
| 5 | [printError(...)](#printError) | 打印错误信息 |
| 6 | [Class(...)](#class) | 定义类 |
| 7 | [Instance(...)](#instance) | 创建类实例 |
| 8 | [GetInst()](#getInst) | 获取类单例 |

<a id="json-decode"></a>
## json.decode

- 参数及类型：
  - data:[**`string`**](../apis/global.md#lua原生数据类型)json字符串
- 返回值及类型：
  - ret:[**`table`**](../apis/global.md#lua原生数据类型)解码后的table
- 该方法的主要作用： 解码json字符串

```lua
   local tab = json.decode('{"a":1,"b":2}')
```

<a id="json-encode"></a>
## json.encode

- 参数及类型：
  - data:[**`table`**](../apis/global.md#lua原生数据类型)table数据
- 返回值及类型：
  - ret:[**`string`**](../apis/global.md#lua原生数据类型)json格式字符串
- 该方法的主要作用： 编码table数据

```lua
   local jsonstr = json.encode({a=1,b=2})
```

<a id="getworld"></a>
## GetWorld

- 参数及类型：
  - 无
- 返回值及类型：
  - ret:[**`table`**](../apis/global.md#lua原生数据类型)世界对象
- 该方法的主要作用： 获取当前世界对象

```lua
   local world = GetWorld()
```

<a id="print"></a>
## print

- 参数及类型：
  - ...:number 或者 string 或者 boolean: 只能传这三种类型数据的不定参数
- 返回值及类型：
  - 无
- 该方法的主要作用： 打印信息

```lua
   print("hello ",1,true)
```

<a id="printerror"></a>
## printError

- 参数及类型：
  - ...:number 或者 string 或者 boolean: 只能传这三种类型数据的不定参数
- 返回值及类型：
  - 无
- 该方法的主要作用： 打印错误信息

```lua
   printError("hello ",1,true)
```

<a id="class"></a>
## Class

- 参数及类型：
  - classname:[**`string`**](../apis/global.md#lua原生数据类型)类名
  - super:string table 父类名 或者 父类原表
  - issingle:[**`boolean`**](../apis/global.md#lua原生数据类型)是否单例
- 返回值及类型：
  - ret:[**`table`**](../apis/global.md#lua原生数据类型)对象定义
- 该方法的主要作用： 定义类对象
- 具体使用案例如下：

```lua
   local classdef = Class("Abc", {}, true)
```

<a id="instance"></a>
## Instance

- 参数及类型：
  - classname:[**`string`**](../apis/global.md#lua原生数据类型)类名
- 返回值及类型：
  - ret:[**`table`**](../apis/global.md#lua原生数据类型)对象实例
- 该方法的主要作用： 创建类实例

```lua
   local instance = Instance("Abc")
   if not instance then
      printError("创建实例失败 请检查类定义issingle 参数是否是false")
   end
```

<a id="getinst"></a>
## GetInst

- 参数及类型：
  - classname:[**`string`**](../apis/global.md#lua原生数据类型)类名
- 返回值及类型：
  - ret:[**`table`**](../apis/global.md#lua原生数据类型)对象实例
- 该方法的主要作用： 获取类单例

```lua
   local instance = GetInst("Abc")
   if not instance then
      printError("获取单例失败 请检查类定义 issingle 参数是否是false")
   end
```
