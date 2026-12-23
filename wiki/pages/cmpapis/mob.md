> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/mob.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="生物对象组件接口"></a>
# 生物对象组件接口

本页介绍生物对象中玩家脚本可访问的组件函数和属性。

示例中的 `virObj` 为已取得的游戏对象，组件须已挂载；`GetComponent` 不会自动添加组件。 公开函数调用和属性写入要求组件有效且启用。属性默认值、范围为配置声明，实际读写以组件行为为准。

| 组件 | 标识 | 专用函数数 | 公开属性数 |
|---|---|---|---|
| [基础状态组件](#component-basestate) | `BaseState` | 4 | 17 |
| [掉落组件](#component-dropitem) | `DropItem` | 0 | 36 |
| [战斗组件](#component-fight) | `Fight` | 0 | 15 |
| [移动组件](#component-move) | `Move` | 9 | 17 |
| [骑乘组件](#component-ride) | `Ride` | 4 | 28 |
| [碰撞组件](#component-collider) | `Collider` | 0 | 10 |
| [生命组件](#component-hp) | `HP` | 0 | 3 |
| [模型组件](#component-model) | `Model` | 45 | 2 |
| [标签组件](#component-tag) | `Tag` | 5 | 0 |
| [变换组件](#component-transform) | `Transform` | 16 | 3 |
| [显示板组件](#component-uibillboard) | `UIBillboard` | 13 | 10 |

<a id="component-common"></a>
## 通用组件接口

以下成员由组件代理统一提供，也适用于没有专用函数的组件。

| 成员 | 说明 |
|---|---|
| `GetName()` | 返回组件标识。 |
| `GetGameObjectId()` | 返回组件所属对象的ID。 |
| `IsValid()` | 返回组件是否有效。 |
| `IsEnable()` | 返回组件是否启用。 |
| `IsEventEnable(fn)` | 查询指定回调是否允许执行；未提供回调时返回nil。 |
| `IsEnableByPos(x, y, z)` | 读取方块坐标处该组件的启用数据；不支持方块数据时返回false。 |
| `SetEnableByPos(x, y, z, flag)` | 写入方块坐标处该组件的启用数据；无返回值。 |
| `__IsDevComponent()` | 返回是否为开发者组件。 |
| `transform` | 只读的变换组件引用，未提供时为nil。 |

<a id="component-basestate"></a>
## 基础状态组件接口 `BaseState`

为生物添加基础状态能力，可配置能力组、移动、交互等开关状态。

<a id="basestate-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `moveGroup` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 移动能力；读取或设置移动能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| `walkingAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 行走 |
| `flyingAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 飞行 |
| `swimmingAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 游泳 |
| `sneakingAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 潜行 |
| `sprintingAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 疾跑 |
| `jumpingAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 跳跃 |
| `blockGroup` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 方块能力；读取或设置方块交互能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| `interactionAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 交互方块 |
| `placeBlockAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 摆放方块 |
| `destroyBlocAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 破坏方块 |
| `itemGroup` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 道具能力；读取或设置道具能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| `useItemAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 使用道具 |
| `pickItemAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 拾取道具 |
| `dropItemAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 丢弃道具 |
| `battleGroup` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 战斗能力；读取或设置战斗能力组开关，不表示组内能力已激活；编辑预制体时不写入底层。 |
| `normalAttackAbility` | **`Mini.CustomData`** | 读写 | 未声明 | 普通攻击 |

属性访问示例：

```lua
local component = virObj:GetComponent("BaseState")
if component then
    local currentValue = component.moveGroup
    -- value 为按属性类型准备的新值
    component.moveGroup = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetAbilityGroupState(...)](#basestate-setabilitygroupstate) | 设置能力组开关 |
| 2 | [GetAbilityGroupState(...)](#basestate-getabilitygroupstate) | 获取能力组开关 |
| 3 | [SetAbilityState(...)](#basestate-setabilitystate) | 设置能力开关 |
| 4 | [GetAbilityState(...)](#basestate-getabilitystate) | 获取能力开关 |

<a id="basestate-setabilitygroupstate"></a>
### SetAbilityGroupState

- 参数及类型：
  - abilityGroupId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力组ID，见EDefaultAbilityGroupID（0～3）。
  - bOpen:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用能力组，false禁用。
- 返回值及类型：
  - result:**`boolean&#124;nil`** 调用底层设置后返回true；没有生物对象或编辑预制体时返回nil。true不验证能力激活或同步结果；现有元数据未声明返回类型。
- 该方法的其他说明：设置生物的内置能力组开关，并由底层标记状态及同步；需要已有标签条件组件，编辑预制体时跳过。此开关不表示能力当前已激活。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityGroupId, bOpen
local component = virObj:GetComponent("BaseState")
if component then
    local result = component:SetAbilityGroupState(abilityGroupId, bOpen)
end
```

<a id="basestate-getabilitygroupstate"></a>
### GetAbilityGroupState

- 参数及类型：
  - abilityGroupId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力组ID，见EDefaultAbilityGroupID（0～3）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回组开关boolean；没有生物对象时返回false；编辑预制体时返回nil；越界组ID会触发底层断言，断言禁用时返回false。
- 该方法的其他说明：查询生物内置能力组的启用开关；不判断该组内各能力是否满足标签条件或正在执行。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityGroupId
local component = virObj:GetComponent("BaseState")
if component then
    local result = component:GetAbilityGroupState(abilityGroupId)
end
```

<a id="basestate-setabilitystate"></a>
### SetAbilityState

- 参数及类型：
  - abilityId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力ID，见EDefaultAbilityID（0～40）。
  - bOpen:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用能力，false禁用。
- 返回值及类型：
  - result:**`boolean&#124;nil`** 调用底层设置后返回true；没有生物对象或编辑预制体时返回nil。true不表示能力已激活或同步完成；现有元数据未声明返回类型。
- 该方法的其他说明：设置生物的单个内置能力开关，并由底层标记状态及同步；需要标签条件组件，编辑预制体时跳过。启用后仍受所属组与标签条件限制。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityId, bOpen
local component = virObj:GetComponent("BaseState")
if component then
    local result = component:SetAbilityState(abilityId, bOpen)
end
```

<a id="basestate-getabilitystate"></a>
### GetAbilityState

- 参数及类型：
  - abilityId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 能力ID，见EDefaultAbilityID（0～40）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回能力开关boolean；没有生物对象时返回false；编辑预制体时返回nil；越界能力ID会触发底层断言，断言禁用时返回false。
- 该方法的其他说明：查询生物单个内置能力的启用开关；不判断所属组、标签条件或能力当前执行状态。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：abilityId
local component = virObj:GetComponent("BaseState")
if component then
    local result = component:GetAbilityState(abilityId)
end
```

<a id="component-dropitem"></a>
## 掉落组件接口 `DropItem`

为生物添加掉落道具能力，可配置掉落条件、产出和冷却规则。

<a id="组件枚举"></a>
### 组件枚举

<a id="dropitem-enum-timeddropconditiongroup"></a>
#### `TimedDropConditionGroup`

此枚举定义在组件源码的局部作用域。

| 枚举项 | 显示名称 |
|---|---|
| `TimedDropConditionGroup.None` | 无 |
| `TimedDropConditionGroup.Strength` | 体力值 |

<a id="dropitem-enum-interactiondroptype"></a>
#### `InteractionDropType`

此枚举定义在组件源码的局部作用域。

| 枚举项 | 显示名称 |
|---|---|
| `InteractionDropType.DropItem` | 道具掉落 |
| `InteractionDropType.ChangeHandItem` | 替换道具 |

<a id="dropitem-enum-interactionrecovertype"></a>
#### `InteractionRecoverType`

此枚举定义在组件源码的局部作用域。

| 枚举项 | 显示名称 |
|---|---|
| `InteractionRecoverType.RecoverOnAfterDrop` | 产出冷却 |
| `InteractionRecoverType.RecoverOnTime` | 定时恢复 |

<a id="dropitem-enum-interactionrecovercondition"></a>
#### `InteractionRecoverCondition`

此枚举定义在组件源码的局部作用域。

| 枚举项 | 显示名称 |
|---|---|
| `InteractionRecoverCondition.None` | 无 |
| `InteractionRecoverCondition.Strength` | 体力值 |

<a id="dropitem-enum-bubbletype"></a>
#### `BubbleType`

此枚举定义在组件源码的局部作用域。

| 枚举项 | 显示名称 |
|---|---|
| `BubbleType.ById` | 气泡ID |
| `BubbleType.ByIdGroup` | 气泡组ID |

<a id="dropitem-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `dropBagItem` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 掉落背包道具 |
| `levelExp` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 掉落等级经验；配置范围：-1～500 |
| `dropExp` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 掉落经验；配置范围：-1～500 |
| `dropExpOdds` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 掉落星星经验概率；配置范围：-1～100 |
| `dropExpBallMin` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 经验球最小值；配置范围：0～100 |
| `dropExpBallMax` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 经验球最大值；配置范围：0～100 |
| `dropItems` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | 未声明 | 掉落物品 |
| `timedDropItems` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 定时掉落 |
| `timedDropCondition` | [**`TimedDropConditionGroup`**](#dropitem-enum-timeddropconditiongroup) | 读写 | `TimedDropConditionGroup.None` | 定时掉落条件 |
| `timedDropGroup` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | 未声明 | 掉落组 |
| `timedDropEffectPosition` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(0,0,0)` | 特效偏移；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| `timedDropEffectScale` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 特效缩放；配置范围：0.01～10 |
| `timedDropEffectDuration` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 特效时长；配置范围：0.01～10 |
| `interactionDropItems` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 交互产出 |
| `interactionItems` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | 未声明 | 交互道具 |
| `interactionDropType` | [**`InteractionDropType`**](#dropitem-enum-interactiondroptype) | 读写 | `InteractionDropType.DropItem` | 产出类型 |
| `interactionRecoverType` | [**`InteractionRecoverType`**](#dropitem-enum-interactionrecovertype) | 读写 | `InteractionRecoverType.RecoverOnAfterDrop` | 恢复时间类型 |
| `interactionRecoverCD` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `10` | 产出冷却；配置范围：0～未设上限 |
| `interactionRecoverTime` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `10` | 恢复时间；配置范围：0～23 |
| `interactionRecoverCondition` | [**`InteractionRecoverCondition`**](#dropitem-enum-interactionrecovercondition) | 读写 | `InteractionRecoverCondition.None` | 产出恢复条件 |
| `interactionRecoverStrength` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `10` | 最小体力值百分比 |
| `interactionRecoverCount` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 产出恢复次数 |
| `interactionTime` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `10` | 交互产出时间 |
| `interactionDropGroup` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | 未声明 | 奖励组 |
| `interactionChangeItemGrop` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | 未声明 | 奖励组 |
| `interactionDropEffectPosition` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(0,0,0)` | 特效偏移；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| `interactionDropEffectScale` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 特效缩放；配置范围：0.01～10 |
| `interactionDropEffectDuration` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 特效时长；配置范围：0.01～10 |
| `interactionDropSubModel` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 产出子模型 |
| `interactionDropSubModelNameForYes` | [**`Mini.String`**](../introduction/componentattr.md#mini-string) | 读写 | `""` | 有产出子模型 |
| `interactionBubbleType` | [**`BubbleType`**](#dropitem-enum-bubbletype) | 读写 | `BubbleType.ById` | 有产出气泡类型 |
| `interactionBubbleId` | [**`Mini.String`**](../introduction/componentattr.md#mini-string) | 读写 | `""` | ID |
| `interactionBubbleGroupId` | [**`Mini.String`**](../introduction/componentattr.md#mini-string) | 读写 | `""` | 组ID |
| `noInteractionBubbleType` | [**`BubbleType`**](#dropitem-enum-bubbletype) | 读写 | `BubbleType.ById` | 无产出气泡类型 |
| `noInteractionBubbleId` | [**`Mini.String`**](../introduction/componentattr.md#mini-string) | 读写 | `""` | ID |
| `noInteractionBubbleGroupId` | [**`Mini.String`**](../introduction/componentattr.md#mini-string) | 读写 | `""` | 组ID |

属性访问示例：

```lua
local component = virObj:GetComponent("DropItem")
if component then
    local currentValue = component.dropBagItem
    -- value 为按属性类型准备的新值
    component.dropBagItem = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-fight"></a>
## 战斗组件接口 `Fight`

为生物添加战斗能力，可配置攻击、防御、受击和战斗目标规则。

<a id="组件枚举-1"></a>
### 组件枚举

<a id="fight-enum-fight-team"></a>
#### `Fight.Team`

| 枚举项 | 显示名称 |
|---|---|
| `Fight.Team.One` | 敌对生物 |
| `Fight.Team.Two` | 中立生物 |
| `Fight.Team.Three` | 无队伍 |
| `Fight.Team.Four` | 队伍1红 |
| `Fight.Team.Five` | 队伍2蓝 |
| `Fight.Team.Six` | 队伍3绿 |
| `Fight.Team.Seven` | 队伍4黄 |
| `Fight.Team.Eight` | 队伍5橙 |
| `Fight.Team.Nine` | 队伍6紫 |

<a id="fight-enum-fight-collidershape"></a>
#### `Fight.ColliderShape`

| 枚举项 | 显示名称 |
|---|---|
| `Fight.ColliderShape.Box` | 立方体 |

<a id="fight-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `team` | [**`Fight.Team`**](#fight-enum-fight-team) | 读写 | `Fight.Team.Three` | 队伍；无队伍与其他为敌对\n敌对生物与非生物队伍为敌对\n中立生物与其他为中立 |
| `viewDistance` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 视野范围；官方制作的AI组件里的卡片读取此参数，以此影响角色的寻敌范围；配置范围：0～64 |
| `attack` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `10` | 攻击力；配置范围：0～1200 |
| `attackElem` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 元素攻击；配置范围：0～1200 |
| `defPhysical` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 物理防御；配置范围：0～1200 |
| `defElem` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 元素防御；配置范围：0～1200 |
| `attackDistance` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 攻击距离；生物：官方制作的AI组件里的卡片读取此参数，以此影响生物的攻击距离。\n玩家：直接改变玩家的攻击距离。；配置范围：1～50 |
| `hurtSound` | [**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) | 读写 | `0` | 受伤音效 |
| `deathSound` | [**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) | 读写 | `0` | 死亡音效 |
| `attackSound` | [**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) | 读写 | `0` | 攻击音效 |
| `repelResist` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 击退抗性；配置范围：0～10000 |
| `colliderShape` | [**`Fight.ColliderShape`**](#fight-enum-fight-collidershape) | 读写 | `Fight.ColliderShape.Box` | 受击盒 |
| `width` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 底边边长；配置范围：0.1～100 |
| `height` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 高度；配置范围：0～100 |
| `boxCenter` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(0,0,0)` | 中心位置 |

属性访问示例：

```lua
local component = virObj:GetComponent("Fight")
if component then
    local currentValue = component.team
    -- value 为按属性类型准备的新值
    component.team = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-move"></a>
## 移动组件接口 `Move`

为生物添加移动能力，可配置行走、奔跑、飞行、跳跃和朝向控制。

<a id="move-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `walkSpeed` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 行走速度；行走速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，其他对象原样传递，实际运动还受底层状态限制。；配置范围：-1～500 |
| `stepSound` | [**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) | 读写 | `0` | 脚步音效；对象移动脚步音效ID或名称；数字ID先转换为音效名称，再写入底层移动组件，实际播放由移动状态驱动。 |
| `saySound` | [**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) | 读写 | `0` | 待机音效；对象发声音效ID或名称；数字ID先转换为音效名称，再写入底层移动组件，不会因属性赋值立即播放。 |
| `runSpeed` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 疾跑速度；奔跑速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，实际运动还受底层状态限制。；配置范围：-1～500 |
| `flySpeed` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 飞行速度；飞行速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，不会因赋值自动进入飞行状态。；配置范围：-1～500 |
| `flyGlideCooldown` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0.1` | 滑翔触发冷却时间；滑翔随机触发检查的冷却时长，单位秒，面板范围0.1～600；还需概率和持续时间均大于0才启用滑翔。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0.1～600 |
| `flyGlideProbability` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 滑翔触发概率；每次滑翔触发检查的概率，0～1，0表示不触发；还需冷却和持续时间大于0。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～1 |
| `flyGlideDuration` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0.1` | 滑翔持续时间；滑翔持续时长，单位秒；还需冷却和概率大于0。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0.1～600 |
| `swimSpeed` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 游泳速度；游泳速度配置，面板范围-1～500；生物读写时分别除以或乘以44与底层换算，实际游泳还受水体和移动状态限制。；配置范围：-1～500 |
| `enableSuspension` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 水中悬浮；是否允许水中悬浮，默认false；实际悬浮仍受底层水体与移动状态限制。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `navAdditionalGroup` | **`Mini.GroupView`** | 读写 | 未声明 | 寻路筛选条件 |
| `navAdditionalWaterSurface` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 水面；是否将水面纳入寻路筛选条件，默认false；配套垂直偏移见waterSurfaceYoffset。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `waterSurfaceYoffset` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 水面方块垂直偏移；水面寻路位置相对水面方块的垂直偏移，单位格，面板范围0～0.9；配合水面筛选使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～0.9 |
| `navAdditionalWaterInner` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 水下；是否将水下位置纳入寻路筛选条件，默认false。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `navAdditionalWaterOnly` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 仅水中；是否将寻路位置限制在水中，默认false；与其他水体筛选条件共同使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `navForceWaterSurface` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 强制水面运动；是否强制使用水面运动，默认false；字段在面板隐藏，实际运动由底层移动逻辑决定。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `jumpSpeed` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `40` | 跳跃力；底层跳跃速度参数，面板范围-1～500；读写原样传给移动组件，不使用行走速度的44倍换算，赋值不会自动起跳。；配置范围：-1～500 |

属性访问示例：

```lua
local component = virObj:GetComponent("Move")
if component then
    local currentValue = component.walkSpeed
    -- value 为按属性类型准备的新值
    component.walkSpeed = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [Jump(...)](#move-jump) | 跳跃 |
| 2 | [AppendSpeed(...)](#move-appendspeed) | 给对象附加一个速度 |
| 3 | [TryActorMoveToActor(...)](#move-tryactormovetoactor) | 移动到目标对象处 |
| 4 | [TryActorMoveToPos(...)](#move-tryactormovetopos) | 移动到目标位置 |
| 5 | [SetFaceDir(...)](#move-setfacedir) | 设置对象朝向 |
| 6 | [GetFaceDir(...)](#move-getfacedir) | 获取对象朝向 |
| 7 | [SetFaceYaw(...)](#move-setfaceyaw) | 设置对象视角偏移角度 |
| 8 | [GetFaceYaw(...)](#move-getfaceyaw) | 获取对象视角偏移角度 |
| 9 | [TurnFaceYaw(...)](#move-turnfaceyaw) | 转动对象横向偏移角度 |

<a id="move-jump"></a>
### Jump

- 参数及类型：无
- 返回值及类型：未声明。
- 该方法的其他说明：向当前actor请求一次跳跃并调用跳跃同步；需要actor存在，实际起跳仍受移动实现与角色状态限制，不返回执行结果。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Move")
if component then
    component:Jump()
end
```

<a id="move-appendspeed"></a>
### AppendSpeed

- 参数及类型：
  - vx:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界X方向附加运动量，旧制单位格/逻辑tick。
  - vy:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界Y方向附加运动量，旧制格/逻辑tick，正值向上。
  - vz:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界Z方向附加运动量，旧制单位格/逻辑tick。
- 返回值及类型：未声明。
- 该方法的其他说明：给当前actor叠加旧移动制的运动冲量；各分量乘100后传入setMotionChange，新移动实现再做兼容换算。数值类型错误或无actor时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：vx, vy, vz
local component = virObj:GetComponent("Move")
if component then
    component:AppendSpeed(vx, vy, vz)
end
```

<a id="move-tryactormovetoactor"></a>
### TryActorMoveToActor

- 参数及类型：
  - target:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标对象数值标识，实际解释待确认。
  - speed:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 移动速度，单位和有效范围待确认。
- 返回值及类型：未声明。
- 该方法的其他说明：将目标对象ID和速度原样交给actor.tryActorMoveToActor；需要number参数和actor。本次检出代码未找到该底层方法的定义/导出，实际可调用性和移动行为待确认，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：target, speed
local component = virObj:GetComponent("Move")
if component then
    component:TryActorMoveToActor(target, speed)
end
```

<a id="move-tryactormovetopos"></a>
### TryActorMoveToPos

- 参数及类型：
  - x:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标世界X坐标，单位格。
  - y:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标世界Y坐标，单位格。
  - z:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 目标世界Z坐标，单位格。
  - speed:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 移动速度，单位和有效范围待确认。
- 返回值及类型：未声明。
- 该方法的其他说明：将目标坐标乘100并把速度原样交给actor.tryActorMoveToPos；需要number参数和actor。本次检出代码未找到该底层方法的定义/导出，实际可调用性与移动行为待确认，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z, speed
local component = virObj:GetComponent("Move")
if component then
    component:TryActorMoveToPos(x, y, z, speed)
end
```

<a id="move-setfacedir"></a>
### SetFaceDir

- 参数及类型：
  - vx:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界朝向向量X分量，无量纲。
  - vy:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界朝向向量Y分量，无量纲，控制俯仰。
  - vz:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 世界朝向向量Z分量；三分量应组成非零方向。
- 返回值及类型：未声明。
- 该方法的其他说明：按世界方向向量设置actor的朝向yaw和pitch；底层将向量转换为角度，需要actor及其移动组件。参数类型错误或无actor时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：vx, vy, vz
local component = virObj:GetComponent("Move")
if component then
    component:SetFaceDir(vx, vy, vz)
end
```

<a id="move-getfacedir"></a>
### GetFaceDir

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 有actor时返回X、Y、Z三个方向分量；actor无移动组件时为0、0、0；没有actor时返回nil（无返回值）。元数据仅声明Mini.Number，完整三返回值见函数注释。
- 该方法的其他说明：读取actor当前yaw和pitch对应的世界朝向向量，以X、Y、Z三个number返回；现有元数据只保留一个Mini.Number类型槽。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Move")
if component then
    local result = component:GetFaceDir()
end
```

<a id="move-setfaceyaw"></a>
### SetFaceYaw

- 参数及类型：
  - yaw:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 绝对水平朝向角，单位度。
- 返回值及类型：未声明。
- 该方法的其他说明：设置actor的水平朝向角yaw，并交由底层更新朝向表现；需要actor及移动组件。本层不归一化或截断角度，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：yaw
local component = virObj:GetComponent("Move")
if component then
    component:SetFaceYaw(yaw)
end
```

<a id="move-getfaceyaw"></a>
### GetFaceYaw

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回yaw角（度）；actor存在但没有移动组件时返回0；没有actor时返回nil。
- 该方法的其他说明：读取actor移动组件保存的绝对水平朝向yaw，单位度；不进行角度归一化。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Move")
if component then
    local result = component:GetFaceYaw()
end
```

<a id="move-turnfaceyaw"></a>
### TurnFaceYaw

- 参数及类型：
  - offset:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 水平朝向增量，单位度，可正可负。
- 返回值及类型：未声明。
- 该方法的其他说明：读取当前yaw后叠加指定角度，调用底层设置水平朝向；需要actor及移动组件才能生效。本层不归一化角度，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：offset
local component = virObj:GetComponent("Move")
if component then
    component:TurnFaceYaw(offset)
end
```

<a id="component-ride"></a>
## 骑乘组件接口 `Ride`

为生物添加骑乘能力，可配置骑乘控制、旋转和可骑乘道具限制。

<a id="组件枚举-2"></a>
### 组件枚举

<a id="ride-enum-ride-ridemobtype"></a>
#### `Ride.RideMobType`

| 枚举项 | 显示名称 |
|---|---|
| `Ride.RideMobType.Forever` | 永久坐骑 |

<a id="ride-enum-ride-ridingconditiontype"></a>
#### `Ride.RidingConditionType`

| 枚举项 | 显示名称 |
|---|---|
| `Ride.RidingConditionType.None` | 无 |
| `Ride.RidingConditionType.UseItem` | 对生物使用道具 |

<a id="ride-enum-ride-ridinghptype"></a>
#### `Ride.RidingHpType`

| 枚举项 | 显示名称 |
|---|---|
| `Ride.RidingHpType.IndependentCalculation` | 独立计算血量 |
| `Ride.RidingHpType.OneHp` | 替角色承受伤害 |

<a id="ride-enum-ride-ridingitempermissiontype"></a>
#### `Ride.RidingItemPermissionType`

| 枚举项 | 显示名称 |
|---|---|
| `Ride.RidingItemPermissionType.None` | 无限制 |
| `Ride.RidingItemPermissionType.BanItem` | 禁止指定道具 |
| `Ride.RidingItemPermissionType.AbleItem` | 仅允许指定道具 |

<a id="ride-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `rideMobType` | [**`Ride.RideMobType`**](#ride-enum-ride-ridemobtype) | 读写 | `Ride.RideMobType.Forever` | 坐骑类型；坐骑类型：0永久，1临时；此属性的类型引用最初声明的完整枚举。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `enableRide` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 骑乘开关；永久坐骑的骑乘开关，默认true；是否能够骑乘还受底层状态及骑乘条件限制。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `foreverSwitch` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 驯服后变永久；临时坐骑驯服后是否转为永久坐骑，默认false。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `tempRideSeconds` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 持续时间(秒)；临时坐骑持续时长，单位秒，面板范围1～99999；底层临时骑乘计时到期后处理下坐骑。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：1～99999 |
| `rideByAISwitch` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 是否切换AI；是否启用临时坐骑行为树AI，默认false；配套BTreeArray及AI间隔、概率和时长配置使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。 |
| `aiIntervalSeconds` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 执行间隔时间(秒)；临时坐骑AI执行间隔，单位秒，面板范围0～99999；仅在临时骑乘与AI相关条件满足时使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～99999 |
| `aiExecProb` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 执行概率；临时坐骑AI每次检查的执行概率，单位百分比，面板范围0～100；底层随机结果与该值比较。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～100 |
| `aiExecSeconds` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `999` | 执行持续时间(秒)；临时坐骑AI单次执行时长，单位秒，面板范围1～99999；仅在AI执行分支中使用。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：1～99999 |
| `ridingConditions` | [**`Ride.RidingConditionType`**](#ride-enum-ride-ridingconditiontype) | 读写 | `Ride.RidingConditionType.None` | 骑乘条件；骑乘条件枚举：0无额外道具条件，1使用道具；写入时更新底层骑乘条件，配套useItem和isUsing使用。 |
| `useItemEnter` | **`Mini.GroupView`** | 读写 | 未声明 | 骑乘条件 |
| `useItem` | [**`Mini.Item`**](../introduction/componentattr.md#mini-item) | 读写 | `29` | 道具；骑乘条件所需道具ID，默认29；字符串先经ModPackMgr分配ID解析，再写入底层，需配合使用道具条件。 |
| `isUsing` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 使用后消耗；满足道具骑乘条件时是否消耗所需道具，默认true；false仍检查道具条件，写入时交给底层骑乘组件。 |
| `isCloseAi` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 骑乘时关闭生物AI；骑乘时是否关闭坐骑AI，默认true；写入时更新底层坐骑配置，不发起骑乘。 |
| `isPlayerContrl` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 骑乘时受控制；是否允许骑乘者控制坐骑，默认true；临时坐骑AI执行期间查询仍为false，写入不发起骑乘。 |
| `speedMultiplier` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1.0` | 速度倍率；骑乘速度倍率，面板范围0.1～10，默认1；写入时交给底层。当前GetSpeedMultiplier未转发底层结果，读取返回nil。；配置范围：0.1～10.0 |
| `isRote` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 自由转动；主座位骑乘者是否可独立旋转，默认true；false跟随坐骑朝向，不是坐骑自身转向开关，其他座位使用各自配置。 |
| `ridePosSetEnter` | **`Mini.GroupView`** | 读写 | 未声明 | 骑乘时角色位置 |
| `rideBone` | **`Mini.SkeletonPoint`** | 读写 | `"200"` | 骑乘时角色位置；主座位绑定的骨骼编号字符串，默认200；写入时转换为数值交给底层，读取返回正编号字符串，非正编号为空串。 |
| `position` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(0,0,0)` | 位置；主座位相对绑定点的位置{x,y,z}，单位格；写入各分量乘100，读取各分量除100，不改变坐骑世界坐标。；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| `scale` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(1,1,1)` | 缩放；主座位骑乘者绑定缩放{x,y,z}，1为原大小；面板各分量范围0.01～999，读写原样交给底层。；配置范围：{x=0.01,y=0.01,z=0.01}～{x=999,y=999,z=999} |
| `rotation` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(0,0,0)` | 旋转；主座位绑定旋转{x,y,z}，单位度；面板各分量范围-360～360，读写原样交给底层。；配置范围：{x=-360,y=-360,z=-360}～{x=360,y=360,z=360} |
| `otherInfo` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` | 乘客位置 |
| `rideHp` | [**`Ride.RidingHpType`**](#ride-enum-ride-ridinghptype) | 读写 | `Ride.RidingHpType.IndependentCalculation` | 骑乘时血量相关；骑乘血量关系：0独立计算，1一体血量；写入时更新底层。当前GetRideHp未转发底层结果，读取返回nil。 |
| `itemPermission` | [**`Ride.RidingItemPermissionType`**](#ride-enum-ride-ridingitempermissiontype) | 读写 | `Ride.RidingItemPermissionType.None` | 骑乘时道具权限；骑乘时道具权限：0无限制，1禁止列表，2允许列表；配套banItems或ableItems使用。当前GetItemPermission未转发底层结果，读取返回nil。 |
| `banItems` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` | 骑乘时禁止道具 |
| `ableItems` | **`Mini.Array`**（元素：**`Mini.CustomData`**） | 读写 | `Mini.Array(Mini.CustomData)` | 骑乘时允许道具 |
| `alignRiderBoneId` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 对齐骑乘者绑点；对齐骑乘者的骨骼绑定点编号，0不启用额外骨骼对齐；底层要求编号大于0且骑乘者身体和实体存在。底层配置加载时读取；本Lua字段没有即时刷新回调，不保证写入后立即改变当前表现。；配置范围：0～未设上限 |
| `skillScriptNames` | [**`Mini.String`**](../introduction/componentattr.md#mini-string) | 读写 | `""` | SkillScriptNames；坐骑技能脚本名称列表，多个名称以竖线\|分隔，空串无技能；底层加载时拆分并初始化技能，不保证脚本存在或即时重载。 |

属性访问示例：

```lua
local component = virObj:GetComponent("Ride")
if component then
    local currentValue = component.rideMobType
    -- value 为按属性类型准备的新值
    component.rideMobType = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetIsPlayerContrl(...)](#ride-setisplayercontrl) | 设置允许受控制 |
| 2 | [GetIsPlayerContrl(...)](#ride-getisplayercontrl) | 获取允许受控制 |
| 3 | [SetIsRote(...)](#ride-setisrote) | 设置允许自由转动 |
| 4 | [GetIsRote(...)](#ride-getisrote) | 获取允许自由转动 |

<a id="ride-setisplayercontrl"></a>
### SetIsPlayerContrl

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许骑乘者控制，false禁止，默认true。
- 返回值及类型：未声明。
- 该方法的其他说明：设置当前坐骑是否接受骑乘者控制，并标记骑乘数据待保存；需要底层RideComponent。临时坐骑AI执行期间控制查询仍为false，不负责发起骑乘。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Ride")
if component then
    component:SetIsPlayerContrl(value)
end
```

<a id="ride-getisplayercontrl"></a>
### GetIsPlayerContrl

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回底层控制开关；临时坐骑AI执行期间为false；未创建底层RideComponent时为nil。
- 该方法的其他说明：读取坐骑当前是否允许骑乘者控制；临时坐骑正在执行AI时底层强制返回false，可能不同于配置开关。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Ride")
if component then
    local result = component:GetIsPlayerContrl()
end
```

<a id="ride-setisrote"></a>
### SetIsRote

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 主座位朝向：true独立旋转，false跟随坐骑，默认true。
- 返回值及类型：未声明。
- 该方法的其他说明：设置主座位骑乘者是否可自由旋转朝向；false时底层按坐骑朝向更新骑乘者及相机，true时允许独立旋转，不是坐骑自身转向开关。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Ride")
if component then
    component:SetIsRote(value)
end
```

<a id="ride-getisrote"></a>
### GetIsRote

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许主座位骑乘者独立旋转，false表示跟随坐骑朝向；无底层RideComponent时返回nil。
- 该方法的其他说明：读取主座位骑乘者是否可独立旋转朝向的开关；其他座位不使用此值。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Ride")
if component then
    local result = component:GetIsRote()
end
```

<a id="component-collider"></a>
## 碰撞组件接口 `Collider`

为对象添加碰撞能力，可配置碰撞体和碰撞检测相关行为。

<a id="组件枚举-3"></a>
### 组件枚举

<a id="collider-enum-collider-physiccollidershape"></a>
#### `Collider.PhysicColliderShape`

| 枚举项 | 显示名称 |
|---|---|
| `Collider.PhysicColliderShape.Capsule` | 胶囊体 |

<a id="collider-enum-collider-nophysccollidershap"></a>
#### `Collider.NoPhyscColliderShap`

| 枚举项 | 显示名称 |
|---|---|
| `Collider.NoPhyscColliderShap.Box` | 立方体 |

<a id="collider-enum-collider-collidertype"></a>
#### `Collider.ColliderType`

| 枚举项 | 显示名称 |
|---|---|
| `Collider.ColliderType.Controller` | 角色控制器 |
| `Collider.ColliderType.Dynamic` | 动态刚体 |
| `Collider.ColliderType.None` | 基础物理 |

<a id="collider-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `physicsType` | [**`Collider.ColliderType`**](#collider-enum-collider-collidertype) | 读写 | `Collider.ColliderType.Controller` | 物理类型；基础物理：冒险原版物理碰撞，不受实体碰撞。\n角色控制器：会受到静态实体的碰撞。\n动态刚体：会受到动态实体的碰撞。 |
| `physicShapeEnter` | **`Mini.GroupView`** | 读写 | 未声明 | 碰撞盒 |
| `nonePhysicShapeEnter` | **`Mini.GroupView`** | 读写 | 未声明 | 碰撞盒 |
| `physicColliderShape` | [**`Collider.PhysicColliderShape`**](#collider-enum-collider-physiccollidershape) | 读写 | `Collider.PhysicColliderShape.Capsule` | 碰撞盒 |
| `noPhysicColliderShape` | [**`Collider.NoPhyscColliderShap`**](#collider-enum-collider-nophysccollidershap) | 读写 | `Collider.NoPhyscColliderShap.Box` | 碰撞盒 |
| `radius` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `DEFAULT_VALUE.BOUND_RADIUS` | 半径；配置范围：0～10 |
| `width` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `DEFAULT_VALUE.BOUND_RADIUS` | 底边边长；配置范围：0.1～100 |
| `height` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `DEFAULT_VALUE.BOUND_HEGHT` | 高度；配置范围：0.1～100 |
| `isUseGravity` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 启用重力 |
| `isCanCollide` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 允许被推动 |

属性访问示例：

```lua
local component = virObj:GetComponent("Collider")
if component then
    local currentValue = component.physicsType
    -- value 为按属性类型准备的新值
    component.physicsType = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-hp"></a>
## 生命组件接口 `HP`

为对象添加生命值能力，可配置最大生命、当前生命和死亡相关行为。

<a id="hp-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `hp` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 当前血量；配置范围：未设下限～99999999 |
| `maxHp` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 血量上限；配置范围：未设下限～99999999 |
| `recover` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `0` | 每秒恢复；配置范围：未设下限～99999999 |

属性访问示例：

```lua
local component = virObj:GetComponent("HP")
if component then
    local currentValue = component.hp
    -- value 为按属性类型准备的新值
    component.hp = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-model"></a>
## 模型组件接口 `Model`

为对象添加模型能力，可配置模型、材质、动画等。

<a id="model-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `model` | [**`Mini.Model`**](../introduction/componentattr.md#mini-model) | 读写 | `""` | 模型；当前模型资源标识字符串，默认空串；写入经SetModel清理材质和子部件缓存并请求换模，资源加载与最终显示异步完成，失败分支也可能已产生清理副作用。 |
| `materialCount` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 只读 | `0` | 材质数量；只读的当前模型子网格材质数量；通过GetSubmeshNum读取，缺少对象或模型组件时返回-1，不证明模型已显示。 |

属性访问示例：

```lua
local component = virObj:GetComponent("Model")
if component then
    local currentValue = component.model
    -- value 为按属性类型准备的新值
    component.model = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [AddAvatarPartModel(...)](#model-addavatarpartmodel) | 添加Avatar部件 |
| 2 | [AlterAvatarPartColor(...)](#model-alteravatarpartcolor) | 请求按三个遮罩区域修改 Avatar 部件颜色，贴图可能异步加载；无返回值 |
| 3 | [AddAnchorMeshItemWithParam(...)](#model-addanchormeshitemwithparam) | 按挂点新增子部件 |
| 4 | [HasAnchorMesh(...)](#model-hasanchormesh) | 检查挂点子部件 |
| 5 | [SetSkinAnchorItemModel(...)](#model-setskinanchoritemmodel) | 设置肤色子部件模型 |
| 6 | [GetAnchorMeshIdByType(...)](#model-getanchormeshidbytype) | 获取挂点子部件索引 |
| 7 | [GetAllAnchorMeshItem(...)](#model-getallanchormeshitem) | 按当前顺序收集模型组件中的全部原生子部件数据 |
| 8 | [SetNeedUpdateSkinEffect(...)](#model-setneedupdateskineffect) | 设置皮肤特效更新 |
| 9 | [SetNeedUpdateRenderYawOffset(...)](#model-setneedupdaterenderyawoffset) | 设置渲染朝向更新 |
| 10 | [SetNeedUpdateLookUp(...)](#model-setneedupdatelookup) | 设置头部视线更新 |
| 11 | [SetVisibility(...)](#model-setvisibility) | 设置模型可见性 |
| 12 | [GetBonePositionByName(...)](#model-getbonepositionbyname) | 获取骨骼世界坐标 |
| 13 | [SetSubMeshVisible(...)](#model-setsubmeshvisible) | 设置身体子网格可见性 |
| 14 | [SetCustomModel(...)](#model-setcustommodel) | 设置自定义模型启用 |
| 15 | [SetAnchorMeshColor(...)](#model-setanchormeshcolor) | 设置子部件染色 |
| 16 | [SetAnchorMeshVisiblity(...)](#model-setanchormeshvisiblity) | 设置子部件可见性 |
| 17 | [GetModelData(...)](#model-getmodeldata) | 获取完整模型数据 |
| 18 | [SetAnchorMeshGroup(...)](#model-setanchormeshgroup) | 用 Mini.Array(Mini.CustomData) 替换当前子部件组，并重建属性变更监听；无返回值 |
| 19 | [GetModel(...)](#model-getmodel) | 获取模型 |
| 20 | [SetModel(...)](#model-setmodel) | 设置模型 |
| 21 | [GetColor(...)](#model-getcolor) | 获取颜色 |
| 22 | [SetColor(...)](#model-setcolor) | 设置颜色 |
| 23 | [GetAlpha(...)](#model-getalpha) | 获取材质透明度 |
| 24 | [SetAlpha(...)](#model-setalpha) | 设置材质透明度 |
| 25 | [PlayAni(...)](#model-playani) | 播放动画 |
| 26 | [AddAnchorMeshItemForTrigger(...)](#model-addanchormeshitemfortrigger) | 新增子部件 |
| 27 | [RemoveAnchorMeshItemByBoneName(...)](#model-removeanchormeshitembybonename) | 删除子部件（骨骼） |
| 28 | [RemoveAnchorMeshItemByName(...)](#model-removeanchormeshitembyname) | 删除子部件（部件名） |
| 29 | [RemoveAnchorMeshItem(...)](#model-removeanchormeshitem) | 删除子部件（编号） |
| 30 | [SetAnchorMeshItemAttribute(...)](#model-setanchormeshitemattribute) | 修改子部件 |
| 31 | [SetSubModelVisible(...)](#model-setsubmodelvisible) | 设置子模型可见性 |
| 32 | [SetMatVector2f(...)](#model-setmatvector2f) | 设置材质着色器的2维向量属性；无返回值，底层布尔结果不向上传递 |
| 33 | [SetMatVector3f(...)](#model-setmatvector3f) | 设置材质三维向量 |
| 34 | [SetMatVector4f(...)](#model-setmatvector4f) | 设置材质着色器的4维向量属性；无返回值，底层布尔结果不向上传递 |
| 35 | [SetMatColor(...)](#model-setmatcolor) | 设置材质颜色属性 |
| 36 | [SetMatFloat(...)](#model-setmatfloat) | 设置材质数值属性 |
| 37 | [SetMatBool(...)](#model-setmatbool) | 设置材质布尔属性 |
| 38 | [SetMatTexture(...)](#model-setmattexture) | 设置材质贴图属性 |
| 39 | [GetMatColor(...)](#model-getmatcolor) | 获取材质颜色属性 |
| 40 | [GetMatFloat(...)](#model-getmatfloat) | 获取材质数值属性 |
| 41 | [GetMatBool(...)](#model-getmatbool) | 获取材质布尔属性 |
| 42 | [GetMatVector2f(...)](#model-getmatvector2f) | 读取材质着色器的2维向量属性；先读组件记录，客户端可回退读取材质 |
| 43 | [GetMatVector3f(...)](#model-getmatvector3f) | 获取材质三维向量 |
| 44 | [GetMatVector4f(...)](#model-getmatvector4f) | 读取材质着色器的4维向量属性；先读组件记录，客户端可回退读取材质 |
| 45 | [IsMatInited(...)](#model-ismatinited) | 查询材质初始化状态 |

<a id="model-addavatarpartmodel"></a>
### AddAvatarPartModel

- 参数及类型：
  - ePart:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar部位编号，见Avatar_Parts枚举。
  - idModel:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar模型ID；非正值用于隐藏部件。
- 返回值及类型：未声明。
- 该方法的其他说明：请求给角色身体添加Avatar模型部件，底层关闭额外检查；需要对象、模型组件及绑定存在，不等待加载，不返回结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：ePart, idModel
local component = virObj:GetComponent("Model")
if component then
    component:AddAvatarPartModel(ePart, idModel)
end
```

<a id="model-alteravatarpartcolor"></a>
### AlterAvatarPartColor

- 参数及类型：
  - idModel:**`number`** Avatar模型ID。
  - ePart:**`number`** Avatar部位编号。
  - aMaskToColors:**`table`** 遮罩1～3的RGB数组，每项为{r,g,b}，通道通常0～1；缺项跳过。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：请求按三个遮罩区域修改 Avatar 部件颜色，贴图可能异步加载；无返回值。 对象或染色绑定不存在时不执行；调用方须保证模型组件及颜色数组有效，本函数不做结构校验。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：idModel, ePart, aMaskToColors
local component = virObj:GetComponent("Model")
if component then
    component:AlterAvatarPartColor(idModel, ePart, aMaskToColors)
end
```

<a id="model-addanchormeshitemwithparam"></a>
### AddAnchorMeshItemWithParam

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 模型资源串，如UGCPackage_s_资源ID或mob_3101。
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 挂点编号，见GunAnchorType或AvatarAnchorType。
  - partType:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 部件类型：0普通，1 Avatar。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回新增部件从1开始的编号，亦为追加后的部件数量；缺少对象、组件或实体导致追加失败时返回0。
- 该方法的其他说明：追加子部件后依次设置类型、挂点和模型；编号只代表新增的数据项，不保证挂点有效或资源已加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr, anchorId, partType
local component = virObj:GetComponent("Model")
if component then
    local result = component:AddAnchorMeshItemWithParam(modelStr, anchorId, partType)
end
```

<a id="model-hasanchormesh"></a>
### HasAnchorMesh

- 参数及类型：
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 枪械或Avatar挂点编号。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 存在至少一个匹配项返回true；参数无效、未找到或缺少对象/组件返回false。
- 该方法的其他说明：检查子部件记录中是否存在指定挂点，不证明当前可见或完成加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：anchorId
local component = virObj:GetComponent("Model")
if component then
    local result = component:HasAnchorMesh(anchorId)
end
```

<a id="model-setskinanchoritemmodel"></a>
### SetSkinAnchorItemModel

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 贴图模型资源串；空字符串恢复原贴图。
- 返回值及类型：未声明。
- 该方法的其他说明：更新已有SKIN挂点贴图部件并请求异步换图，不新增部件；缺少对象或组件时不执行，无返回值，不保证加载成功。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr
local component = virObj:GetComponent("Model")
if component then
    component:SetSkinAnchorItemModel(modelStr)
end
```

<a id="model-getanchormeshidbytype"></a>
### GetAnchorMeshIdByType

- 参数及类型：
  - anchorId:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 枪械或Avatar挂点编号。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回首个匹配项从0开始的索引；参数无效、未找到或缺少对象/组件时返回-1。
- 该方法的其他说明：读取首个匹配挂点的底层索引，从0开始；传给本组件大多数子部件修改接口前须加1。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：anchorId
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetAnchorMeshIdByType(anchorId)
end
```

<a id="model-getallanchormeshitem"></a>
### GetAllAnchorMeshItem

- 参数及类型：无
- 返回值及类型：
  - result:**`table`** items 从 1 开始的原生子部件数据列表；没有部件或未取得对象/模型组件时为空表。
- 该方法的其他说明：按当前顺序收集模型组件中的全部原生子部件数据。 数据含 modelStr、boneName、anchorId、partType、position、rotation、scale、visibility、partName 等底层字段；position 未除以 100，不能直接当作 SetAnchorMeshGroup 的场景位置使用。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetAllAnchorMeshItem()
end
```

<a id="model-setneedupdateskineffect"></a>
### SetNeedUpdateSkinEffect

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用皮肤特效更新，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置角色身体的皮肤特效更新开关；依赖对象、模型组件、绑定及身体，不代表立即刷新或同步完成，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = virObj:GetComponent("Model")
if component then
    component:SetNeedUpdateSkinEffect(flag)
end
```

<a id="model-setneedupdaterenderyawoffset"></a>
### SetNeedUpdateRenderYawOffset

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用渲染朝向更新，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置角色身体的渲染朝向偏移更新开关，启用时还将现有主模型局部旋转清零；缺少对象、组件、绑定或身体时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = virObj:GetComponent("Model")
if component then
    component:SetNeedUpdateRenderYawOffset(flag)
end
```

<a id="model-setneedupdatelookup"></a>
### SetNeedUpdateLookUp

- 参数及类型：
  - flag:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true允许头部视线更新，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置角色身体的头部视线更新开关；实际执行还受动画能否转头等条件影响，缺少对象、组件、绑定或身体时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：flag
local component = virObj:GetComponent("Model")
if component then
    component:SetNeedUpdateLookUp(flag)
end
```

<a id="model-setvisibility"></a>
### SetVisibility

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏。
  - forceSet:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 强制设置，默认false；同值仍会跳过。
- 返回值及类型：未声明。
- 该方法的其他说明：设置模型可见性；同值时提前返回。非单机路径在编辑器隐藏期间请求显示时只记录状态，组件禁用时底层可能不应用，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value, forceSet
local component = virObj:GetComponent("Model")
if component then
    component:SetVisibility(value, forceSet)
end
```

<a id="model-getbonepositionbyname"></a>
### GetBonePositionByName

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 主模型中的真实骨骼名称。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 首个返回值为是否找到骨骼；成功还返回原生世界坐标X/Y/Z，失败时为false,0,0,0。缺少对象、组件、绑定、主模型、骨架或骨骼均视为失败；后3个返回值未单独声明类型槽。
- 该方法的其他说明：查询主模型骨骼的原生世界坐标；需有主模型与蒙皮骨架。本函数不做除100换算，实际共返回成功标志及X/Y/Z三个数值，当前单返回槽仅声明首个标志。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetBonePositionByName(name)
end
```

<a id="model-setsubmeshvisible"></a>
### SetSubMeshVisible

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 角色身体的子网格名称。
  - isshow:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏，默认false。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 存在目标网格时返回身体显示接口结果；名称类型错误、无对象或找不到网格时返回false。
- 该方法的其他说明：先检查角色身体是否存在该子网格，再请求设置其显示状态；不修改子部件组中的visibility。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name, isshow
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetSubMeshVisible(name, isshow)
end
```

<a id="model-setcustommodel"></a>
### SetCustomModel

- 参数及类型：
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用自定义模型，false禁用。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 布尔参数且调用到模型组件时返回true；缺少对象或组件时返回false；参数类型错误时实际返回nil。
- 该方法的其他说明：设置模型组件启用状态，不代表资源已经加载或模型当前可见。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetCustomModel(value)
end
```

<a id="model-setanchormeshcolor"></a>
### SetAnchorMeshColor

- 参数及类型：
  - r:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 红通道，通常0～1。
  - g:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 绿通道，通常0～1。
  - b:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 蓝通道，通常0～1。
  - iMesh:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始，0不表示全部。
  - ePart:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) Avatar部位编号。
  - idModel:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 原贴图与遮罩使用的Avatar模型ID。
  - iMask:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 染色遮罩编号：1、2、3。
- 返回值及类型：未声明。
- 该方法的其他说明：请求设置指定子部件的一个遮罩染色区域；参数均须为数字，缺少组件/实体或编号越界时不执行，不保证贴图处理或最终显示完成，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：r, g, b, iMesh, ePart, idModel, iMask
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshColor(r, g, b, iMesh, ePart, idModel, iMask)
end
```

<a id="model-setanchormeshvisiblity"></a>
### SetAnchorMeshVisiblity

- 参数及类型：
  - iMesh:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0表示全部。
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示，false隐藏。
- 返回值及类型：未声明。
- 该方法的其他说明：记录并请求应用指定或全部子部件的可见性；加载期间可延后应用，Avatar项经身体Avatar组件处理，其他项更新绑定物体，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：iMesh, visible
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshVisiblity(iMesh, visible)
end
```

<a id="model-getmodeldata"></a>
### GetModelData

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 返回紧凑JSON字符串；底层无组件数据时为空字符串，缺少对象或模型组件时返回nil。
- 该方法的其他说明：读取包含运行期间已写入修改的模型组件JSON数据，不等待异步加载，也不证明客户端最终显示状态。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetModelData()
end
```

<a id="model-setanchormeshgroup"></a>
### SetAnchorMeshGroup

- 参数及类型：
  - value:**`userdata`** Mini.Array(Mini.CustomData)部件组；位置用场景单位、旋转用度，空数组清空。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：用 Mini.Array(Mini.CustomData) 替换当前子部件组，并重建属性变更监听；无返回值。 校验失败或缺少对象/组件时不执行。普通部件使用 boneName 或 gunAnchorPoint，Avatar 部件使用 avatarAnchorPoint 并请求 Avatar 优先级刷新；资源加载另行完成。 普通部件的非空骨骼名优先，并将输入项的 gunAnchorPoint/avatarAnchorPoint 改为 -1；本接口可能修改传入数组项。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshGroup(value)
end
```

<a id="model-getmodel"></a>
### GetModel

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 返回模型资源串；未取得对象或模型组件时返回 nil。
- 该方法的其他说明：读取当前模型组件记录的资源标识字符串，不等待模型加载完成。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetModel()
end
```

<a id="model-setmodel"></a>
### SetModel

- 参数及类型：
  - value:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 类型_标识形式的模型资源串，如mob_3101或itemprefab_预制ID。
- 返回值及类型：
  - result:**`boolean&#124;nil`** 本声明不开放返回槽。非字符串、缺下划线或解锁检查失败返回false；预制、模板、肤色部件分支返回底层结果，对象/组件数据分支返回布尔值，普通已解锁资源提交后为true；道具/方块及缺少组件等底部路径返回nil。失败前也可能已清理缓存或旧部件。
- 该方法的其他说明：按模型资源串设置对象模型；会清空材质和子部件缓存，模型串改变时先移除旧子部件。资源加载与最终显示另行完成；本声明未开放实际返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetModel(value)
end
```

<a id="model-getcolor"></a>
### GetColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
- 返回值及类型：
  - result:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) 返回小写 0xrrggbb 字符串；索引越界时为 0xffffff，未取得对象或模型组件时为 nil。
- 该方法的其他说明：读取指定材质的 RGB 颜色并转换为十六进制字符串；实际返回字符串，沿用现有 Mini.Color 类型槽。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetColor(index)
end
```

<a id="model-setcolor"></a>
### SetColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - value:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) RGB数值、十六进制串或{r,g,b}，通道0～255，忽略Alpha。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质 RGB 颜色，Alpha 固定为 1；编号 0 或合并子网格模型会设置全部材质。参数错误时不执行，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, value
local component = virObj:GetComponent("Model")
if component then
    component:SetColor(index, value)
end
```

<a id="model-getalpha"></a>
### GetAlpha

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回 0～1 的材质不透明度；索引越界时底层返回 0，未取得对象或模型组件时返回 1.0。
- 该方法的其他说明：读取指定材质的不透明度，不等待模型加载；0 全透明，1 完全不透明。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetAlpha(index)
end
```

<a id="model-setalpha"></a>
### SetAlpha

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 不透明度，0透明、1不透明；超范围截断。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质不透明度，底层将数值截断至 0～1；模型加载期间可先记录，最终表现受材质支持情况影响，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, value
local component = virObj:GetComponent("Model")
if component then
    component:SetAlpha(index, value)
end
```

<a id="model-playani"></a>
### PlayAni

- 参数及类型：
  - tag:**`Mini.ModelAction`** 模型动画名称或编号。
  - speed:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 播放速度倍率，1为原速。
  - isLoop:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true循环播放，false单次播放。
- 返回值及类型：
  - result:**`boolean`** 本声明不开放返回槽。参数无效、缺少对象/组件或动画绑定时返回false；其他情况返回底层布尔结果，当前底层提交后为true，不确认动画存在或播放完成。
- 该方法的其他说明：将动画标识转换为字符串后请求角色播放动画；循环参数转换为角色动画循环模式。实际布尔返回值未在本声明中开放，不代表动画已显示。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tag, speed, isLoop
local component = virObj:GetComponent("Model")
if component then
    local result = component:PlayAni(tag, speed, isLoop)
end
```

<a id="model-addanchormeshitemfortrigger"></a>
### AddAnchorMeshItemForTrigger

- 参数及类型：
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 子部件模型资源串，如mob_3101。
  - boneName:**`Mini.SkeletonPoint`** 骨骼挂点名称；为空时使用头部挂点。
  - pos:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 挂点相对位置{x,y,z}，场景单位；省略不设置。
  - scale:**`Mini.Scale`** 各轴缩放{x,y,z}，1为原大小；省略不设置。
  - rotate:**`Mini.Rotation`** 局部欧拉角{x,y,z}，单位度；省略不设置。
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 子部件名称，允许重名；省略时自动命名。
- 返回值及类型：未声明。
- 该方法的其他说明：追加一个子部件并设置模型、挂点及局部变换；非空挂点名交给底层校验，空挂点名改用头部挂点。无返回值，追加成功不代表模型已加载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：modelStr, boneName, pos, scale, rotate, partName
local component = virObj:GetComponent("Model")
if component then
    component:AddAnchorMeshItemForTrigger(modelStr, boneName, pos, scale, rotate, partName)
end
```

<a id="model-removeanchormeshitembybonename"></a>
### RemoveAnchorMeshItemByBoneName

- 参数及类型：
  - boneName:**`Mini.SkeletonPoint`** 需要删除的骨骼挂点名称。
- 返回值及类型：未声明。
- 该方法的其他说明：删除骨骼挂点名完全匹配的所有子部件，并提交部件变更；无匹配时不删除，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：boneName
local component = virObj:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItemByBoneName(boneName)
end
```

<a id="model-removeanchormeshitembyname"></a>
### RemoveAnchorMeshItemByName

- 参数及类型：
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 需要删除的子部件名称；重名项一起删除。
- 返回值及类型：未声明。
- 该方法的其他说明：删除部件标识完全匹配的所有子部件，并提交部件变更；重名部件会一起删除，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：partName
local component = virObj:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItemByName(partName)
end
```

<a id="model-removeanchormeshitem"></a>
### RemoveAnchorMeshItem

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0删除全部。
- 返回值及类型：未声明。
- 该方法的其他说明：按当前顺序删除子部件；小于等于 0 时删除全部，大于 0 时删除指定编号，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index
local component = virObj:GetComponent("Model")
if component then
    component:RemoveAnchorMeshItem(index)
end
```

<a id="model-setanchormeshitemattribute"></a>
### SetAnchorMeshItemAttribute

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 子部件编号，从1开始；小于等于0修改全部。
  - modelStr:[**`Mini.Model`**](../introduction/componentattr.md#mini-model) 子部件模型资源串，如mob_3101。
  - boneName:**`Mini.SkeletonPoint`** 骨骼挂点名称；为空时保留原挂点。
  - pos:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 挂点相对位置{x,y,z}，场景单位；省略保留原值。
  - scale:**`Mini.Scale`** 各轴缩放{x,y,z}，1为原大小；省略保留原值。
  - rotate:**`Mini.Rotation`** 局部欧拉角{x,y,z}，单位度；省略保留原值。
  - partName:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 子部件名称，允许重名；省略保留原名。
- 返回值及类型：未声明。
- 该方法的其他说明：修改已有子部件的模型、名称与局部变换；编号小于等于 0 时遍历全部。非空骨骼名提交底层校验，空值保留原挂点；不新增部件，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, modelStr, boneName, pos, scale, rotate, partName
local component = virObj:GetComponent("Model")
if component then
    component:SetAnchorMeshItemAttribute(index, modelStr, boneName, pos, scale, rotate, partName)
end
```

<a id="model-setsubmodelvisible"></a>
### SetSubModelVisible

- 参数及类型：
  - name:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 当前模型中的子模型名称。
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true显示、false隐藏；兼容字符串true/false。
- 返回值及类型：
  - result:**`boolean`** 本声明不开放返回槽。参数有效且调用到模型组件时返回true，仅表示已提交；参数类型错误或缺少对象/组件时返回false，不验证子模型名称是否存在。
- 该方法的其他说明：记录指定子模型名称的可见性并请求更新，主模型加载期间延后应用；实际布尔返回值未在本声明中开放，true 仅表示已提交给模型组件。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：name, visible
local component = virObj:GetComponent("Model")
if component then
    local result = component:SetSubModelVisible(name, visible)
end
```

<a id="model-setmatvector2f"></a>
### SetMatVector2f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始，0表示全部。
  - key:**`string`** 着色器二维向量属性名。
  - valueTable:**`table`** 二维向量{x,y}，单位由着色器属性定义。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：设置材质着色器的2维向量属性；无返回值，底层布尔结果不向上传递。 需先等待 IsMatInited() 为 true；模型加载期间底层拒绝设置。编号 0 或合并子网格模型会设置全部材质，参数错误或缺少对象/组件时不执行。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatVector2f(index, key, valueTable)
end
```

<a id="model-setmatvector3f"></a>
### SetMatVector3f

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器三维向量属性名。
  - valueTable:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 三维向量{x,y,z}，单位由着色器属性定义。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器三维向量，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatVector3f(index, key, valueTable)
end
```

<a id="model-setmatvector4f"></a>
### SetMatVector4f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始，0表示全部。
  - key:**`string`** 着色器四维向量属性名。
  - valueTable:**`table`** 四维向量{x,y,z,w}，单位由着色器属性定义。
- 返回值及类型：未声明（简写开放配置未提供返回类型）。
- 该方法的其他说明：设置材质着色器的4维向量属性；无返回值，底层布尔结果不向上传递。 需先等待 IsMatInited() 为 true；模型加载期间底层拒绝设置。编号 0 或合并子网格模型会设置全部材质，参数错误或缺少对象/组件时不执行。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatVector4f(index, key, valueTable)
end
```

<a id="model-setmatcolor"></a>
### SetMatColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器颜色属性名。
  - valueTable:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) RGBA颜色表{r,g,b,a}，四通道必填，通常0～255。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器RGBA颜色，需先等待IsMatInited()为true；加载期间底层拒绝设置。参数类型错误或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, valueTable
local component = virObj:GetComponent("Model")
if component then
    component:SetMatColor(index, key, valueTable)
end
```

<a id="model-setmatfloat"></a>
### SetMatFloat

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器数值属性名。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 属性数值，单位和范围由着色器定义。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器数值属性，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = virObj:GetComponent("Model")
if component then
    component:SetMatFloat(index, key, value)
end
```

<a id="model-setmatbool"></a>
### SetMatBool

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器关键字名称。
  - value:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true启用关键字，false关闭。
- 返回值及类型：未声明。
- 该方法的其他说明：设置材质着色器布尔关键字，需先等待IsMatInited()为true；参数错误、仍在加载或缺少对象/组件时不执行，底层布尔结果不向上传递，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = virObj:GetComponent("Model")
if component then
    component:SetMatBool(index, key, value)
end
```

<a id="model-setmattexture"></a>
### SetMatTexture

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始，0表示全部。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 非空的着色器贴图属性名。
  - value:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 贴图标识：8_云资源两段ID、0_内置UI资源ID或本地资源路径。
- 返回值及类型：未声明。
- 该方法的其他说明：请求设置和加载材质贴图，需先等待IsMatInited()为true；参数错误、名称/资源为空、仍在加载或缺少对象/组件时不执行，不保证异步加载成功，底层返回值不向上传递。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key, value
local component = virObj:GetComponent("Model")
if component then
    component:SetMatTexture(index, key, value)
end
```

<a id="model-getmatcolor"></a>
### GetMatColor

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器颜色属性名。
- 返回值及类型：
  - result:[**`Mini.Color`**](../introduction/componentattr.md#mini-color) 返回含r/g/b/a的表，底层归一化通道各乘255，不取整；编号越界或未找到属性时四通道均为255。参数类型错误或缺少对象/组件时返回nil。
- 该方法的其他说明：先读组件记录的颜色属性，客户端可回退读取材质；实际返回普通Lua表{r,g,b,a}，使用Mini.Color描述同形颜色数据，不构造Mini.Color实例。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatColor(index, key)
end
```

<a id="model-getmatfloat"></a>
### GetMatFloat

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器数值属性名。
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 返回记录或材质中的数值；编号越界或未找到属性时为1.0，参数类型错误或缺少对象/组件时返回nil。
- 该方法的其他说明：先读组件记录的数值属性，客户端可回退读取材质。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatFloat(index, key)
end
```

<a id="model-getmatbool"></a>
### GetMatBool

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器关键字名称。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 返回关键字状态；编号越界、关键字不存在或未启用时为false，参数类型错误或缺少对象/组件时为nil。
- 该方法的其他说明：先读组件记录的布尔关键字，客户端可回退读取材质。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatBool(index, key)
end
```

<a id="model-getmatvector2f"></a>
### GetMatVector2f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始。
  - key:**`string`** 着色器二维向量属性名。
- 返回值及类型：
  - result:**`table&#124;nil`** value 含 x/y 数值字段的表，返回原始分量；编号越界或未找到属性时为零向量，参数类型错误或缺少对象/组件时为 nil。
- 该方法的其他说明：读取材质着色器的2维向量属性；先读组件记录，客户端可回退读取材质。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatVector2f(index, key)
end
```

<a id="model-getmatvector3f"></a>
### GetMatVector3f

- 参数及类型：
  - index:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 材质序号，从1开始。
  - key:[**`Mini.String`**](../introduction/componentattr.md#mini-string) 着色器三维向量属性名。
- 返回值及类型：
  - result:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 返回含x/y/z的原始数值表；编号越界或未找到属性时各分量均为0，参数类型错误或缺少对象/组件时为nil。
- 该方法的其他说明：先读组件记录的三维向量，客户端可回退读取材质；实际返回普通Lua表{x,y,z}，Mini.Vec3只描述同形数据，不执行坐标换算。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatVector3f(index, key)
end
```

<a id="model-getmatvector4f"></a>
### GetMatVector4f

- 参数及类型：
  - index:**`number`** 材质序号，从1开始。
  - key:**`string`** 着色器四维向量属性名。
- 返回值及类型：
  - result:**`table&#124;nil`** value 含 x/y/z/w 数值字段的表，返回原始分量；编号越界或未找到属性时为零向量，参数类型错误或缺少对象/组件时为 nil。
- 该方法的其他说明：读取材质着色器的4维向量属性；先读组件记录，客户端可回退读取材质。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：index, key
local component = virObj:GetComponent("Model")
if component then
    local result = component:GetMatVector4f(index, key)
end
```

<a id="model-ismatinited"></a>
### IsMatInited

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 底层不再等待模型加载时返回true；仍在等待或缺少对象/组件时返回false。
- 该方法的其他说明：查询模型组件是否结束等待模型加载阶段，可作SetMat系列前置条件；不证明所有异步贴图或最终画面已完成。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Model")
if component then
    local result = component:IsMatInited()
end
```

<a id="component-tag"></a>
## 标签组件接口 `Tag`

为对象添加标签能力，可添加、删除、查询和同步标签。

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [AddTag(...)](#tag-addtag) | 添加标签 |
| 2 | [DeleteTag(...)](#tag-deletetag) | 删除标签 |
| 3 | [ClearTag(...)](#tag-cleartag) | 清空标签 |
| 4 | [HasTag(...)](#tag-hastag) | 查找标签 |
| 5 | [GetTag(...)](#tag-gettag) | 获取标签 |

<a id="tag-addtag"></a>
### AddTag

- 参数及类型：
  - tags:**`Mini.Tag`** 标签字符串或数组；仅含字母、数字、下划线和点。
  - icount:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 引用计数，默认1；小于等于0按1处理。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 至少一个字符串标签被底层添加时返回true（包含已有标签计数增加）；方块对象、无组件、标签无法转换或没有可添加项时返回false。
- 该方法的其他说明：给非方块对象添加一个或多个标签的引用计数，已有同名标签则累加；首次访问可能创建底层标签组件。仅处理不含非法字符的字符串，部分成功即返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, icount
local component = virObj:GetComponent("Tag")
if component then
    local result = component:AddTag(tags, icount)
end
```

<a id="tag-deletetag"></a>
### DeleteTag

- 参数及类型：
  - tags:**`Mini.Tag`** 要删除的标签字符串或数组。
  - icount:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 删除的引用计数，默认0；小于等于0完整删除。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 至少一个指定标签存在且被底层处理时为true，不代表所有标签都存在或均已完全移除；方块、无组件、输入无法转换或全未命中时为false。
- 该方法的其他说明：从非方块对象删除一个或多个标签的引用计数；计数减至0时移除标签。首次访问可能创建底层标签组件，任一标签存在并被处理即返回true。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, icount
local component = virObj:GetComponent("Tag")
if component then
    local result = component:DeleteTag(tags, icount)
end
```

<a id="tag-cleartag"></a>
### ClearTag

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 底层标签组件存在并调用Clear后返回nil；方块对象或组件不可用时返回false。现有Mini.Bool声明保留，实际成功分支不是true。
- 该方法的其他说明：清空非方块对象的所有标签及引用计数；首次访问可能创建底层标签组件。当前成功分支调用void接口，不返回成功布尔值。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Tag")
if component then
    local result = component:ClearTag()
end
```

<a id="tag-hastag"></a>
### HasTag

- 参数及类型：
  - tags:**`Mini.Tag`** 要查找的标签字符串或数组。
  - mathcmode:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 匹配方式：1（All）全部，2（Any）任意，必填。
  - bexactmatch:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true精确匹配，false前缀匹配，必填。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 符合所选全部/任意及精确/前缀规则时为true；未命中、标签为空或无法转换、匹配方式非number、精确标志非boolean、方块预制编辑对象或无组件时为false。
- 该方法的其他说明：查询对象标签是否按全部或任意条件命中；非方块首次访问可能创建标签组件，运行时方块查询道具配置标签，编辑中的方块预制对象不支持。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：tags, mathcmode, bexactmatch
local component = virObj:GetComponent("Tag")
if component then
    local result = component:HasTag(tags, mathcmode, bexactmatch)
end
```

<a id="tag-gettag"></a>
### GetTag

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Array`**（元素类型：**`Mini.Tag`**） 非方块有标签时返回字符串数组table，顺序未保证；无标签或无组件时返回nil。方块预制编辑对象返回nil，其他方块转发Service.Item:GetTags的数组或nil。
- 该方法的其他说明：获取标签名称列表，不返回引用计数；非方块首次访问可能创建标签组件，运行时方块返回道具配置标签。脚本可读取返回列表，当前触发器尚未支持此标签数组返回槽。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Tag")
if component then
    local result = component:GetTag()
end
```

<a id="component-transform"></a>
## 变换组件接口 `Transform`

为对象添加变换能力，可配置和读写位置、旋转、缩放等空间信息。

<a id="transform-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `position` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(0,0,0)` | 位置；对象Actor相对父节点的局部位置（格），含x、y、z；底层100单位为1格。读取实时位置，写入有效向量后请求实体动作同步；无Actor时不生效，本属性不单独保存或重置。；配置范围：{x=-(math.pow(2,31)-1),y=-(math.pow(2,31)-1),z=-(math.pow(2,31)-1)}～{x=(math.pow(2,31)-1),y=(math.pow(2,31)-1),z=(math.pow(2,31)-1)} |
| `scale` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(1,1,1)` | 缩放；对象Actor相对父节点的三轴缩放倍率，1为原尺寸。读取实时缩放，写入各轴至少0.01并更新自动平铺及实体动作同步；面板0.1～999，直接脚本设置无此上限，本属性不单独保存或重置。；配置范围：{x=0.1,y=0.1,z=0.1}～{x=999,y=999,z=999} |
| `rotation` | [**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) | 读写 | `Mini.Vec3(0,0,0)` | 旋转；对象Actor相对父节点的欧拉角（度），含x、y、z。读取由底层四元数换算，写入有效向量后请求实体动作同步，Lua不限制角度范围；本属性不单独保存或重置。 |

属性访问示例：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local currentValue = component.position
    -- value 为按属性类型准备的新值
    component.position = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetPosition(...)](#transform-setposition) | 设置局部坐标 |
| 2 | [GetPosition(...)](#transform-getposition) | 获取局部坐标 |
| 3 | [GetWorldPosition(...)](#transform-getworldposition) | 获取世界坐标 |
| 4 | [SetWorldPosition(...)](#transform-setworldposition) | 设置世界坐标 |
| 5 | [GetScale(...)](#transform-getscale) | 获取局部缩放 |
| 6 | [SetScale(...)](#transform-setscale) | 设置局部缩放 |
| 7 | [GetWorldScale(...)](#transform-getworldscale) | 获取世界缩放 |
| 8 | [SetWorldScale(...)](#transform-setworldscale) | 设置世界缩放 |
| 9 | [GetRotationEuler(...)](#transform-getrotationeuler) | 获取局部旋转 |
| 10 | [SetRotationEuler(...)](#transform-setrotationeuler) | 设置局部旋转 |
| 11 | [GetWorldRotationEuler(...)](#transform-getworldrotationeuler) | 获取世界旋转 |
| 12 | [SetWorldRotationEuler(...)](#transform-setworldrotationeuler) | 设置世界旋转 |
| 13 | [GetRotation(...)](#transform-getrotation) | 读取对象Actor相对父节点的局部旋转四元数 |
| 14 | [SetRotation(...)](#transform-setrotation) | 设置局部旋转四元数 |
| 15 | [GetWorldRotation(...)](#transform-getworldrotation) | 读取对象Actor的世界旋转四元数 |
| 16 | [SetWorldRotation(...)](#transform-setworldrotation) | 设置世界旋转四元数 |

<a id="transform-setposition"></a>
### SetPosition

- 参数及类型：
  - x:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 相对父节点的局部坐标，含数值x、y、z，1格对应底层100单位；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，未限制数值范围。
  - y:**`number&#124;nil`** y坐标，单位为格；单向量调用时省略，三数值调用时必须提供。
  - z:**`number&#124;nil`** z坐标，单位为格；单向量调用时省略，三数值调用时必须提供。
- 返回值及类型：未声明。
- 该方法的其他说明：设置对象Actor相对父节点的局部坐标，单位为格；实体对象写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = virObj:GetComponent("Transform")
if component then
    component:SetPosition(x, y, z)
end
```

<a id="transform-getposition"></a>
### GetPosition

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 返回含x、y、z的Mini.Vec3，表示相对父节点的局部坐标，单位为格；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor相对父节点的局部坐标，将底层坐标除以100换算为格。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetPosition()
end
```

<a id="transform-getworldposition"></a>
### GetWorldPosition

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 返回含x、y、z的Mini.Vec3，表示世界坐标，单位为格；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor的世界坐标，将底层坐标除以100换算为格。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetWorldPosition()
end
```

<a id="transform-setworldposition"></a>
### SetWorldPosition

- 参数及类型：
  - x:[**`Mini.Vec3`**](../introduction/componentattr.md#mini-vec3) 世界坐标，含数值x、y、z，1格对应底层100单位；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，未限制数值范围。
  - y:**`number&#124;nil`** y坐标，单位为格；单向量调用时省略，三数值调用时必须提供。
  - z:**`number&#124;nil`** z坐标，单位为格；单向量调用时省略，三数值调用时必须提供。
- 返回值及类型：未声明。
- 该方法的其他说明：设置对象Actor的世界坐标，单位为格；实体对象写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = virObj:GetComponent("Transform")
if component then
    component:SetWorldPosition(x, y, z)
end
```

<a id="transform-getscale"></a>
### GetScale

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Scale`** 返回含x、y、z的Mini.Vec3，表示相对父节点的局部缩放，1为原尺寸、无单位；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor相对父节点的局部三轴缩放倍率。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetScale()
end
```

<a id="transform-setscale"></a>
### SetScale

- 参数及类型：
  - x:**`Mini.Scale`** 相对父节点的局部三轴倍率，1表示原尺寸，无单位；脚本支持含数值x、y、z的table或x、y、z三个数值，单个userdata不会按向量处理。各轴最小0.01，无代码上限；属性面板0.1至999不是本接口限制。无默认值。
  - y:**`number&#124;nil`** y轴倍率；单table调用时省略，三数值调用时必须提供。
  - z:**`number&#124;nil`** z轴倍率；单table调用时省略，三数值调用时必须提供。
- 返回值及类型：未声明。
- 该方法的其他说明：设置对象Actor相对父节点的局部缩放，各轴小于或等于0.01时截断为0.01；更新自动平铺，并对实体请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = virObj:GetComponent("Transform")
if component then
    component:SetScale(x, y, z)
end
```

<a id="transform-getworldscale"></a>
### GetWorldScale

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Scale`** 返回含x、y、z的Mini.Vec3，表示世界缩放，1为原尺寸、无单位；gameObject或Actor不存在时返回nil。
- 该方法的其他说明：读取对象Actor的世界三轴缩放倍率。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetWorldScale()
end
```

<a id="transform-setworldscale"></a>
### SetWorldScale

- 参数及类型：
  - x:**`Mini.Scale`** 世界三轴倍率，1表示原尺寸，无单位；脚本支持含数值x、y、z的table或x、y、z三个数值，单个userdata不会按向量处理。各轴最小0.01，无代码上限；属性面板0.1至999不是本接口限制。无默认值。
  - y:**`number&#124;nil`** y轴倍率；单table调用时省略，三数值调用时必须提供。
  - z:**`number&#124;nil`** z轴倍率；单table调用时省略，三数值调用时必须提供。
- 返回值及类型：未声明。
- 该方法的其他说明：设置对象Actor的世界缩放，各轴小于或等于0.01时截断为0.01；更新自动平铺，并对实体请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = virObj:GetComponent("Transform")
if component then
    component:SetWorldScale(x, y, z)
end
```

<a id="transform-getrotationeuler"></a>
### GetRotationEuler

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Rotation`** 返回含x、y、z的Mini.Vec3，表示相对父节点的局部欧拉角，单位为度；gameObject或Actor不存在时返回nil。欧拉角由底层四元数转换，数值表达不保证与设置时相同。
- 该方法的其他说明：读取对象Actor相对父节点的局部旋转，并转换为欧拉角。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetRotationEuler()
end
```

<a id="transform-setrotationeuler"></a>
### SetRotationEuler

- 参数及类型：
  - x:**`Mini.Rotation`** 相对父节点的局部欧拉角，含数值x、y、z，单位为度；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，Lua不限制角度范围。
  - y:**`number&#124;nil`** y轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。
  - z:**`number&#124;nil`** z轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。
- 返回值及类型：未声明。
- 该方法的其他说明：设置对象Actor相对父节点的局部欧拉角，单位为度；实体写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = virObj:GetComponent("Transform")
if component then
    component:SetRotationEuler(x, y, z)
end
```

<a id="transform-getworldrotationeuler"></a>
### GetWorldRotationEuler

- 参数及类型：无
- 返回值及类型：
  - result:**`Mini.Rotation`** 返回含x、y、z的Mini.Vec3，表示世界欧拉角，单位为度；gameObject或Actor不存在时返回nil。欧拉角由底层四元数转换，数值表达不保证与设置时相同。
- 该方法的其他说明：读取对象Actor的世界旋转，并转换为欧拉角。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetWorldRotationEuler()
end
```

<a id="transform-setworldrotationeuler"></a>
### SetWorldRotationEuler

- 参数及类型：
  - x:**`Mini.Rotation`** 世界欧拉角，含数值x、y、z，单位为度；触发器传一个向量，脚本也可传x、y、z三个数值。无默认值，Lua不限制角度范围。
  - y:**`number&#124;nil`** y轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。
  - z:**`number&#124;nil`** z轴角度，单位为度；单向量调用时省略，三数值调用时必须提供。
- 返回值及类型：未声明。
- 该方法的其他说明：设置对象Actor的世界欧拉角，单位为度；实体写入后请求ActionGroup或MotionGroup同步。缺少Actor时不处理，无返回值。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z
local component = virObj:GetComponent("Transform")
if component then
    component:SetWorldRotationEuler(x, y, z)
end
```

<a id="transform-getrotation"></a>
### GetRotation

- 参数及类型：无
- 返回值及类型：
  - result:**`userdata&#124;nil`** rotation Rainbow.Quaternionf四元数，分量无角度单位；gameObject或Actor不存在时为nil。
- 该方法的其他说明：读取对象Actor相对父节点的局部旋转四元数。 返回值可通过rotation.x、rotation.y、rotation.z、rotation.w读取四个分量。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetRotation()
end
```

<a id="transform-setrotation"></a>
### SetRotation

- 参数及类型：
  - x:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数x分量，或含x、y、z、w的Rainbow.Quaternionf；分量无单位，无默认值。
  - y:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数y分量；单userdata调用时省略，四数值调用时必须提供。
  - z:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数z分量；单userdata调用时省略，四数值调用时必须提供。
  - w:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数w分量；单userdata调用时省略，四数值调用时必须提供。
- 返回值及类型：未声明。
  - 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。
- 该方法的其他说明：设置对象Actor相对父节点的局部旋转四元数。 支持一个四元数userdata或四个数值，普通table不作为四元数重载；缺少Actor或分量时不写入。 实体写入后请求ActionGroup或MotionGroup同步，无返回值；Lua不校验归一化或分量范围。 触发器使用 x、y、z、w 四个数值槽；脚本仍可使用原有单 userdata 重载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z, w
local component = virObj:GetComponent("Transform")
if component then
    component:SetRotation(x, y, z, w)
end
```

<a id="transform-getworldrotation"></a>
### GetWorldRotation

- 参数及类型：无
- 返回值及类型：
  - result:**`userdata&#124;nil`** rotation Rainbow.Quaternionf四元数，分量无角度单位；gameObject或Actor不存在时为nil。
- 该方法的其他说明：读取对象Actor的世界旋转四元数。 返回值可通过rotation.x、rotation.y、rotation.z、rotation.w读取四个分量。
- 开放方式：仅配置了脚本访问，未声明触发器参数信息。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("Transform")
if component then
    local result = component:GetWorldRotation()
end
```

<a id="transform-setworldrotation"></a>
### SetWorldRotation

- 参数及类型：
  - x:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数x分量，或含x、y、z、w的Rainbow.Quaternionf；分量无单位，无默认值。
  - y:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数y分量；单userdata调用时省略，四数值调用时必须提供。
  - z:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数z分量；单userdata调用时省略，四数值调用时必须提供。
  - w:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 四元数w分量；单userdata调用时省略，四数值调用时必须提供。
- 返回值及类型：未声明。
  - 返回说明：无返回值；不提供最终显示、执行或同步成功的确认。
- 该方法的其他说明：设置对象Actor的世界旋转四元数。 支持一个四元数userdata或四个数值，普通table不作为四元数重载；缺少Actor或分量时不写入。 实体写入后请求ActionGroup或MotionGroup同步，无返回值；Lua不校验归一化或分量范围。 触发器使用 x、y、z、w 四个数值槽；脚本仍可使用原有单 userdata 重载。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：x, y, z, w
local component = virObj:GetComponent("Transform")
if component then
    component:SetWorldRotation(x, y, z, w)
end
```

<a id="component-uibillboard"></a>
## 显示板组件接口 `UIBillboard`

在场景对象上显示图片、文字、进度条或界面。

<a id="uibillboard-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `commonTitle` | **`Mini.GroupView`** | 读写 | 未声明 | 全局公共显示设置（全部通用） |
| `defaultVisible` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 默认显示；显示板默认显示开关，默认true；已启动时写入请求刷新逻辑显隐。最终可见还受编辑器隐藏、宿主显隐、显示距离和面板就绪状态限制。 |
| `width` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `2` | 宽；显示板物理宽度（米），默认2，面板范围0～200；已启动时写入请求刷新尺寸，提交Host时换算并四舍五入为厘米，最少1厘米、最多200米。直接写属性不按面板范围截断保存值。；配置范围：0～200 |
| `height` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `2` | 高；显示板物理高度（米），默认2，面板范围0～200；已启动时写入请求刷新尺寸，提交Host时换算并四舍五入为厘米，最少1厘米、最多200米。直接写属性不按面板范围截断保存值。；配置范围：0～200 |
| `backgroundColor` | [**`Mini.Color`**](../introduction/componentattr.md#mini-color) | 读写 | `Mini.Color(128,128,128,255)` | 底板颜色；公共底板颜色，Mini.Color的RGBA分量通常为0～255，默认128/128/128/255；四类内容通用，已启动时写入请求刷新，底板不透明度另由backgroundOpacity控制。 |
| `overallColor` | [**`Mini.Color`**](../introduction/componentattr.md#mini-color) | 读写 | `Mini.Color(255,255,255,255)` | 整体颜色；整体颜色，Mini.Color的RGBA分量通常为0～255，默认不透明白色；四类内容通用，已启动时写入请求刷新，整体不透明度另由overallOpacity控制。 |
| `backgroundOpacity` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 底板不透明度；公共底板不透明度（%），0透明、100不透明，默认100；四类内容通用，已启动时写入请求刷新。面板和SetBackgroundOpacity限制0～100，直接属性写入不在此截断。；配置范围：0～100 |
| `overallOpacity` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `100` | 整体不透明度；显示板整体不透明度（%），0透明、100不透明，默认100；四类内容通用，已启动时写入请求刷新。面板和SetOverallOpacity限制0～100，直接属性写入不在此截断。；配置范围：0～100 |
| `emissionIntensity` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 发光强度；自发光强度，无量纲，默认1，面板范围0～2；lightMode为1时影响发光，已启动时写入请求刷新。SetLight仅在自发光模式接受并截断0～2，直接属性写入不在此截断。；配置范围：0～2 |
| `displayDistance` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `30` | 显示距离上限；显示距离上限（米），默认30，面板及SetDisplayDistance范围1～64；已启动时写入请求更新Host距离，换算为厘米。直接属性值小于等于0时底层按不限处理，不在此按面板范围截断。；配置范围：1～64 |

属性访问示例：

```lua
local component = virObj:GetComponent("UIBillboard")
if component then
    local currentValue = component.commonTitle
    -- value 为按属性类型准备的新值
    component.commonTitle = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetVisible(...)](#uibillboard-setvisible) | 设置显示状态 |
| 2 | [IsVisible(...)](#uibillboard-isvisible) | 是否可见 |
| 3 | [GetType(...)](#uibillboard-gettype) | 获取显示板类型 |
| 4 | [GetInterface(...)](#uibillboard-getinterface) | 获取显示板界面 |
| 5 | [SetWidth(...)](#uibillboard-setwidth) | 设置宽度 |
| 6 | [SetHeight(...)](#uibillboard-setheight) | 设置高度 |
| 7 | [SetBackgroundOpacity(...)](#uibillboard-setbackgroundopacity) | 设置底板不透明度 |
| 8 | [SetOverallOpacity(...)](#uibillboard-setoverallopacity) | 设置整体不透明度 |
| 9 | [SmoothChangeAttr(...)](#uibillboard-smoothchangeattr) | 平滑改变显示板属性 |
| 10 | [SetLight(...)](#uibillboard-setlight) | 设置发光强度 |
| 11 | [SetDisplayDistance(...)](#uibillboard-setdisplaydistance) | 设置显示距离 |
| 12 | [SetBackgroundColor(...)](#uibillboard-setbackgroundcolor) | 设置底板颜色 |
| 13 | [SetOverallColor(...)](#uibillboard-setoverallcolor) | 设置整体颜色 |

<a id="uibillboard-setvisible"></a>
### SetVisible

- 参数及类型：
  - visible:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 是否显示，true显示、false隐藏。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数为 boolean 并写入 defaultVisible 时返回 true；否则返回 false。
- 该方法的其他说明：设置默认显示状态，已启动时请求刷新表现；最终是否可见还受编辑器隐藏、显示距离和面板就绪状态影响。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：visible
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetVisible(visible)
end
```

<a id="uibillboard-isvisible"></a>
### IsVisible

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) defaultVisible 不为 false 且未被编辑器隐藏时返回 true，否则返回 false。
- 该方法的其他说明：查询 defaultVisible 与编辑器隐藏标记组合出的逻辑可见状态，不检查面板创建结果或摄像机距离。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:IsVisible()
end
```

<a id="uibillboard-gettype"></a>
### GetType

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 原样返回 contentType；正常枚举为 0 图片、1 文字、2 进度条、3 自定义界面。
- 该方法的其他说明：读取当前 contentType 属性，不进行类型切换或面板创建。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:GetType()
end
```

<a id="uibillboard-getinterface"></a>
### GetInterface

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.String`**](../introduction/componentattr.md#mini-string) contentType 为 Interface（3）且 uiProjectId 为非空字符串时返回该字符串；其他情况返回 nil。
- 该方法的其他说明：读取界面类型显示板绑定的非空 UI 工程 ID，不检查工程资源是否存在或界面是否已创建。
- 具体使用案例如下：

```lua
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:GetInterface()
end
```

<a id="uibillboard-setwidth"></a>
### SetWidth

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 宽度（米），0～200，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示板宽度属性，数值截断到 0～200 米；提交 Host 的显示尺寸换算后四舍五入到厘米，最小为 1 厘米，已启动时请求刷新。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetWidth(state)
end
```

<a id="uibillboard-setheight"></a>
### SetHeight

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 高度（米），0～200，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示板高度属性，数值截断到 0～200 米；提交 Host 的显示尺寸换算后四舍五入到厘米，最小为 1 厘米，已启动时请求刷新。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetHeight(state)
end
```

<a id="uibillboard-setbackgroundopacity"></a>
### SetBackgroundOpacity

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 底板不透明度（%），0～100，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置底板不透明度并请求刷新表现；数值截断到 0～100，0 为透明，100 为不透明。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetBackgroundOpacity(state)
end
```

<a id="uibillboard-setoverallopacity"></a>
### SetOverallOpacity

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 整体不透明度（%），0～100，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示板整体不透明度并请求刷新表现；数值截断到 0～100，0 为透明，100 为不透明。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetOverallOpacity(state)
end
```

<a id="uibillboard-smoothchangeattr"></a>
### SmoothChangeAttr

- 参数及类型：
  - property:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 属性：11底板不透明度、12整体不透明度、13发光。
  - time:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 动画时长（秒），小于等于0时立即应用。
  - ptype:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 1增加、2减少，其他有效数值设为目标。
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 变化量或目标值；不透明度0～100，发光0～2。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数或属性不支持、发光模式不符时返回 false；无 Host 时记录目标后返回 true；已有 Host 时返回动画调用结果或 false。动画调用前已写入目标，false 不保证属性未改变。
- 该方法的其他说明：按线性动画修改整体不透明度、底板不透明度或自发光强度；先记录截断后的目标值，同一属性的新调用替换旧动画。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：property, time, ptype, value
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SmoothChangeAttr(property, time, ptype, value)
end
```

<a id="uibillboard-setlight"></a>
### SetLight

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 发光强度，0～2，仅自发光模式有效。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 参数为 number 且为自发光模式时写入属性并返回 true；参数类型错误或非自发光模式返回 false。
- 该方法的其他说明：仅在自发光模式 Emissive（1）下设置发光强度，并请求刷新生成内容；数值截断到 0～2。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetLight(state)
end
```

<a id="uibillboard-setdisplaydistance"></a>
### SetDisplayDistance

- 参数及类型：
  - state:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 显示距离上限（米），1～64，超范围截断。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 写入属性并请求刷新时返回 true；参数不是 number 时返回 false，不代表面板已创建或最终显示成功。
- 该方法的其他说明：设置显示距离上限，数值截断到 1～64 米；已启动时请求更新 Host 可见距离，内部换算为厘米。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：state
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetDisplayDistance(state)
end
```

<a id="uibillboard-setbackgroundcolor"></a>
### SetBackgroundColor

- 参数及类型：
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) RGB/ARGB颜色数值（0～0xFFFFFFFF）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 数值在允许范围内并转换、写入属性时返回 true；非 number 或范围外返回 false。
- 该方法的其他说明：设置底板颜色并请求刷新；颜色数值先向下取整，不接受十六进制字符串或 Mini.Color 对象。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetBackgroundColor(value)
end
```

<a id="uibillboard-setoverallcolor"></a>
### SetOverallColor

- 参数及类型：
  - value:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) RGB/ARGB颜色数值（0～0xFFFFFFFF）。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) 数值在允许范围内并转换、写入属性时返回 true；非 number 或范围外返回 false。
- 该方法的其他说明：设置显示板整体颜色并请求刷新；颜色数值先向下取整，不接受十六进制字符串或 Mini.Color 对象。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = virObj:GetComponent("UIBillboard")
if component then
    local result = component:SetOverallColor(value)
end
```
