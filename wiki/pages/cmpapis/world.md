> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/world.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="世界对象组件接口"></a>
# 世界对象组件接口

本页介绍世界对象中玩家脚本可访问的组件函数和属性。

示例中的 `virObj` 为已取得的游戏对象，组件须已挂载；`GetComponent` 不会自动添加组件。 公开函数调用和属性写入要求组件有效且启用。属性默认值、范围为配置声明，实际读写以组件行为为准。

| 组件 | 标识 | 专用函数数 | 公开属性数 |
|---|---|---|---|
| [城市生成组件](#component-citygen) | `CityGen` | 1 | 1 |
| [背包展示平台道具仓库组件](#component-worldrulebackpackplatformtab) | `WorldRuleBackPackPlatformTab` | 0 | 3 |
| [基础环境组件](#component-worldrulebasesetting) | `WorldRuleBaseSetting` | 0 | 7 |
| [相机设置组件](#component-worldrulecamerasetting) | `WorldRuleCameraSetting` | 0 | 3 |
| [云服设定组件](#component-worldrulecloudsetting) | `WorldRuleCloudSetting` | 0 | 3 |
| [物理设定组件](#component-worldrulephysicalsetting) | `WorldRulePhysicalSetting` | 0 | 1 |
| [天空盒组件](#component-worldruleskybox) | `WorldRuleSkybox` | 0 | 2 |
| [声音组件](#component-worldrulesound) | `WorldRuleSound` | 0 | 9 |
| [特殊设定组件](#component-worldrulespecialsetting) | `WorldRuleSpecialSetting` | 0 | 6 |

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

<a id="component-citygen"></a>
## 城市生成组件接口 `CityGen`

为世界或玩家提供城镇查找与生成相关能力，可配置城镇发现范围。

<a id="citygen-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `isTpBack` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 转编辑后返回出生点；此组件只在随机地形生效，若在编辑模式下走过的地形不会再刷新城镇。\n打开此开关后，运行转编辑后返回出生点 |

属性访问示例：

```lua
local component = virObj:GetComponent("CityGen")
if component then
    local currentValue = component.isTpBack
    -- value 为按属性类型准备的新值
    component.isTpBack = value
end
```

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [FindCity(...)](#citygen-findcity) | 查找城镇 |

<a id="citygen-findcity"></a>
### FindCity

- 参数及类型：
  - uin:**`Mini.Player`** 玩家数值Uin，不接受玩家对象。
  - range:[**`Mini.Number`**](../introduction/componentattr.md#mini-number) 搜索范围，单位格，须大于0。
- 返回值及类型：
  - result:[**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) true表示底层已受理搜索，或世界不支持查找而已发送未找到提示，不表示找到了城镇。参数无效、无玩家/世界/城镇管理器、远端世界或所需区块提供器缺失时返回false。
- 该方法的其他说明：以指定玩家在其当前世界中的位置为中心请求查找城镇，并走现有结果提示路径；不生成城镇，也不使用组件宿主世界代替玩家世界。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：uin, range
local component = virObj:GetComponent("CityGen")
if component then
    local result = component:FindCity(uin, range)
end
```

<a id="component-worldrulebackpackplatformtab"></a>
## 背包展示平台道具仓库组件接口 `WorldRuleBackPackPlatformTab`

为世界添加背包平台页签规则，可配置背包分类显示。

<a id="worldrulebackpackplatformtab-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `backPackPlatformTab` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 背包展示平台道具仓库；开启选项后玩家背包上会新增一个“道具仓库”的背包页签，里面会有道具仓库、图鉴仓库还有蓝图仓库共三个页签。<br>- 道具仓库支持提取玩家账户下的平台道具，如活动获得的烟花、密码箱、生物蛋等。<br>- 图鉴仓库展示玩家当前已解锁和未解锁的图鉴列表。<br>道具和蓝图需要你允许后才能提取和复印，否则只能查阅。 |
| `backPackWithdrawToBackpack` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 可提取仓库道具到背包 |
| `blueprintCopy` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 可从蓝图背包复印蓝图 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRuleBackPackPlatformTab")
if component then
    local currentValue = component.backPackPlatformTab
    -- value 为按属性类型准备的新值
    component.backPackPlatformTab = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-worldrulebasesetting"></a>
## 基础环境组件接口 `WorldRuleBaseSetting`

为世界添加基础环境规则，可配置时间、天气等基础设置。

<a id="组件枚举"></a>
### 组件枚举

<a id="worldrulebasesetting-enum-worldrulebasesetting-weathertype"></a>
#### `WorldRuleBaseSetting.WeatherType`

| 枚举项 | 显示名称 |
|---|---|
| `WorldRuleBaseSetting.WeatherType.Random` | 随机天气 |
| `WorldRuleBaseSetting.WeatherType.Sunny` | 晴天 |
| `WorldRuleBaseSetting.WeatherType.Rainy` | 雨天 |
| `WorldRuleBaseSetting.WeatherType.Thunderstorm` | 雷暴 |
| `WorldRuleBaseSetting.WeatherType.Bad` | 恶劣天气 |
| `WorldRuleBaseSetting.WeatherType.Snowy` | 下雪 |
| `WorldRuleBaseSetting.WeatherType.Sandstorm` | 沙尘暴 |
| `WorldRuleBaseSetting.WeatherType.Rainstorm` | 暴风雨 |
| `WorldRuleBaseSetting.WeatherType.Snowstorm` | 暴风雪 |
| `WorldRuleBaseSetting.WeatherType.Aurora` | 极光天 |
| `WorldRuleBaseSetting.WeatherType.VoidFog` | 虚空浓雾 |

<a id="worldrulebasesetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `curTime` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `8` | 当前时间；配置范围：0～23 |
| `timeLocked` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 时间锁定 |
| `timeSpeed` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 时间流逝倍数；配置范围：1～100 |
| `weather` | [**`WorldRuleBaseSetting.WeatherType`**](#worldrulebasesetting-enum-worldrulebasesetting-weathertype) | 读写 | `WorldRuleBaseSetting.WeatherType.Sunny` | 天气 |
| `isCreateSnow` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 是否生成雪块 |
| `gravity` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `1` | 重力倍数；配置范围：0.1～10 |
| `temperature` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 温度系统 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRuleBaseSetting")
if component then
    local currentValue = component.curTime
    -- value 为按属性类型准备的新值
    component.curTime = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-worldrulecamerasetting"></a>
## 相机设置组件接口 `WorldRuleCameraSetting`

<a id="worldrulecamerasetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `noCheckPointsJumping` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 禁止跳转打卡点 |
| `nocameraMoving` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 禁止玩法自由移动模式；开启后,将禁止在玩法运行中使用相机视角中的“自由”视角 |
| `noCameraMovingEdit` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 禁止玩法创建、编辑运镜；开启后,将禁止在玩法运行中创建和编辑相机的运镜 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRuleCameraSetting")
if component then
    local currentValue = component.noCheckPointsJumping
    -- value 为按属性类型准备的新值
    component.noCheckPointsJumping = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-worldrulecloudsetting"></a>
## 云服设定组件接口 `WorldRuleCloudSetting`

为世界添加云服设定规则，可配置云服相关开关。

<a id="组件枚举-1"></a>
### 组件枚举

<a id="worldrulecloudsetting-enum-worldrulecloudsetting-gamemodetype"></a>
#### `WorldRuleCloudSetting.GameModeType`

| 枚举项 | 显示名称 |
|---|---|
| `WorldRuleCloudSetting.GameModeType.Custom` | 普通游戏 |
| `WorldRuleCloudSetting.GameModeType.Cloud` | 云服游戏 |

<a id="worldrulecloudsetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `gameMode` | [**`WorldRuleCloudSetting.GameModeType`**](#worldrulecloudsetting-enum-worldrulecloudsetting-gamemodetype) | 读写 | `WorldRuleCloudSetting.GameModeType.Custom` | 游戏类型；此项配置仅发布为游戏时生效 |
| `singlePlay` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 允许单人模式游玩；详情页展示单人游戏入口，单人模式数据与云服数据不互通 |
| `privateCloud` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 允许创建私人云服；允许玩家通过使用私人云服房间券来创建私人云服房间。私人云服房间数据与公共云服房间数据互通 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRuleCloudSetting")
if component then
    local currentValue = component.gameMode
    -- value 为按属性类型准备的新值
    component.gameMode = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-worldrulephysicalsetting"></a>
## 物理设定组件接口 `WorldRulePhysicalSetting`

为世界添加物理设定规则，可配置全局物理参数。

<a id="worldrulephysicalsetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `playerCollision` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 玩家间碰撞 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRulePhysicalSetting")
if component then
    local currentValue = component.playerCollision
    -- value 为按属性类型准备的新值
    component.playerCollision = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-worldruleskybox"></a>
## 天空盒组件接口 `WorldRuleSkybox`

为世界添加天空盒规则，可配置天空盒和环境表现。

<a id="worldruleskybox-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `skybox` | **`Mini.SkyBox`** | 读写 | 未声明 | 环境设置 |
| `filter` | **`Mini.SkyBoxFilter`** | 读写 | 未声明 | 滤镜设置 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRuleSkybox")
if component then
    local currentValue = component.skybox
    -- value 为按属性类型准备的新值
    component.skybox = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-worldrulesound"></a>
## 声音组件接口 `WorldRuleSound`

为世界添加声音规则，可配置背景音乐和环境音效。

<a id="组件枚举-2"></a>
### 组件枚举

<a id="worldrulesound-enum-worldrulesound-backgroundmusictype"></a>
#### `WorldRuleSound.backgroundMusicType`

| 枚举项 | 显示名称 |
|---|---|
| `WorldRuleSound.backgroundMusicType.Default` | 默认音乐 |
| `WorldRuleSound.backgroundMusicType.Speed` | 加速世界 |
| `WorldRuleSound.backgroundMusicType.Clever` | 古灵精怪 |
| `WorldRuleSound.backgroundMusicType.Chinese` | 中国风 |
| `WorldRuleSound.backgroundMusicType.Fight` | 战斗 |
| `WorldRuleSound.backgroundMusicType.Lonely` | 孤独上帝 |
| `WorldRuleSound.backgroundMusicType.Decrypt` | 解密氛围 |
| `WorldRuleSound.backgroundMusicType.Explode` | 爆炸 |
| `WorldRuleSound.backgroundMusicType.Soccer` | 足球场 |
| `WorldRuleSound.backgroundMusicType.None` | 无音乐 |

<a id="worldrulesound-enum-worldrulesound-ratiopec"></a>
#### `WorldRuleSound.ratioPec`

| 枚举项 | 显示名称 |
|---|---|
| `WorldRuleSound.ratioPec.pec1` | 1% |
| `WorldRuleSound.ratioPec.pec5` | 5% |
| `WorldRuleSound.ratioPec.pec10` | 10% |
| `WorldRuleSound.ratioPec.pec25` | 25% |
| `WorldRuleSound.ratioPec.pec50` | 50% |
| `WorldRuleSound.ratioPec.pec100` | 100% |

<a id="worldrulesound-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `backgroundMusic` | [**`WorldRuleSound.backgroundMusicType`**](#worldrulesound-enum-worldrulesound-backgroundmusictype) | 读写 | `WorldRuleSound.backgroundMusicType.Default` | 背景音乐 |
| `soundEffect` | **`Mini.GroupView`** | 读写 | `true` | 音效 |
| `stepSound` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 玩家脚步 |
| `hurtSound` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 玩家受击 |
| `mobSound` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 生物 |
| `musicPlayer` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 音乐播放器 |
| `spaceVoice` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `false` | 空间语音；开启后，地图语音走空间音频的配置。玩家的语音会根据配置距离进行衰减。 |
| `attenuationGrid` | [**`Mini.Number`**](../introduction/componentattr.md#mini-number) | 读写 | `10` | 从某格开始衰减；玩家可以在你设定的方块格数内听到他人语音，超过格数后开始衰减。；配置范围：1～100 |
| `attenuationRatio` | [**`WorldRuleSound.ratioPec`**](#worldrulesound-enum-worldrulesound-ratiopec) | 读写 | `WorldRuleSound.ratioPec.pec10` | 每格衰减比例；玩家在你设定的方块格数内外语音会开始衰减，衰减比例由读此配置。 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRuleSound")
if component then
    local currentValue = component.backgroundMusic
    -- value 为按属性类型准备的新值
    component.backgroundMusic = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。

<a id="component-worldrulespecialsetting"></a>
## 特殊设定组件接口 `WorldRuleSpecialSetting`

为世界添加特殊设定规则，可配置特殊玩法开关。

<a id="worldrulespecialsetting-properties"></a>
### 公开属性

| 属性 | 类型 | 权限 | 声明默认值 | 说明 |
|---|---|---|---|---|
| `playerWeaponSkin` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 武器皮肤加成 |
| `playerRoleSpecial` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 允许特长生效 |
| `voidNight` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 虚空之夜 |
| `callRider` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 坐骑宠物 |
| `adventureTaskSwitch` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 冒险任务；仅对冒险模式生效 |
| `technologyTree` | [**`Mini.Bool`**](../introduction/componentattr.md#mini-bool) | 读写 | `true` | 科技树；仅对冒险模式生效 |

属性访问示例：

```lua
local component = virObj:GetComponent("WorldRuleSpecialSetting")
if component then
    local currentValue = component.playerWeaponSkin
    -- value 为按属性类型准备的新值
    component.playerWeaponSkin = value
end
```

未声明组件专用函数，可使用本页列出的通用组件接口。
