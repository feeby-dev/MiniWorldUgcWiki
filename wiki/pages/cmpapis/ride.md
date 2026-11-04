> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/ride.html>（抓取于 2026-11-04）

# 骑乘组件接口 `Ride`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetIsPlayerContrl(...)](#setisplayercontrl) | 设置允许受控制 |
| 2 | [GetIsPlayerContrl(...)](#getisplayercontrl) | 获取允许受控制 |
| 3 | [SetIsRote(...)](#setisrote) | 设置允许自由转动 |
| 4 | [GetIsRote(...)](#getisrote) | 获取允许自由转动 |

## SetIsPlayerContrl

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许骑乘者控制，false禁止，默认true。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置当前坐骑是否接受骑乘者控制，并标记骑乘数据待保存；需要底层RideComponent。临时坐骑AI执行期间控制查询仍为false，不负责发起骑乘。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("Ride")
if component then
    component:SetIsPlayerContrl(value)
end
```

## GetIsPlayerContrl

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回底层控制开关；临时坐骑AI执行期间为false；未创建底层RideComponent时为nil。
- 该方法的其他说明：读取坐骑当前是否允许骑乘者控制；临时坐骑正在执行AI时底层强制返回false，可能不同于配置开关。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Ride")
if component then
    local result = component:GetIsPlayerContrl()
end
```

## SetIsRote

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 主座位朝向：true独立旋转，false跟随坐骑，默认true。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：设置主座位骑乘者是否可自由旋转朝向；false时底层按坐骑朝向更新骑乘者及相机，true时允许独立旋转，不是坐骑自身转向开关。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("Ride")
if component then
    component:SetIsRote(value)
end
```

## GetIsRote

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许主座位骑乘者独立旋转，false表示跟随坐骑朝向；无底层RideComponent时返回nil。
- 该方法的其他说明：读取主座位骑乘者是否可独立旋转朝向的开关；其他座位不使用此值。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Ride")
if component then
    local result = component:GetIsRote()
end
```
