> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/data_files/componentwiki.html>（抓取于 2026-12-23）
> 可见性：🔒 隐藏页面：未发现从官网公开入口可达的链接，接口可用性需自行验证

<a id="组件总表-——-迷你世界"></a>
# 组件总表 —— 迷你世界

> **关于本文档**：本文档收录迷你世界编辑器面向玩家开放的官方组件，按对象类型分类，逐个说明其**属性、用法与配置方式**，方便查阅与配置。

> 共收录 71 个组件。

<a id="目录"></a>
## 目录

- **世界组件**（18）
  - 背包展示平台道具仓库
  - 场景UI
  - 城市生成
  - 基础环境
  - 开局设定
  - 模组设置
  - 生成建筑
  - 生成生物
  - 声音
  - 数据保存
  - 特殊设定
  - 天空盒
  - 物理设定
  - 云服设定
  - 战斗设定
  - 重生设定
  - 重置地图
  - HUD 界面
- **方块组件**（5）
  - 道具特效
  - 方块
  - 方块材质
  - 路障
  - 箱子填充物
- **生物组件**（3）
  - 骑乘组件
  - 生物
  - AI组件
- **玩家/角色组件**（11）
  - 背包组件
  - 掉落
  - 基础状态
  - 碰撞
  - 生存组件
  - 生命
  - 玩家控制
  - 氧气
  - 移动
  - 战斗
  - 状态
- **道具组件**（12）
  - 包裹
  - 弹药/投掷物
  - 道具
  - 工具
  - 弓
  - 耐久度
  - 枪械
  - 枪械
  - 食物
  - 使用
  - 手持
  - 装备
- **状态效果组件**（8）
  - 发射投掷物
  - 方块堆叠效果组件
  - 方块食用效果组件
  - 恢复
  - 施加状态
  - 通用方块放置组件
  - 引发爆炸
  - 造成伤害
- **通用/对象组件**（9）
  - 变换
  - 反弹组件
  - 模型
  - 区域
  - 特效
  - 位置
  - 物理
  - 音效
  - 运动器组件
- **编辑类组件**（5）
  - 标签
  - 配方
  - 熔炼
  - 页面设置
  - 状态
- **附录**
  - 脚本组件 API 常见陷阱

---

<a id="世界组件"></a>
# 世界组件

> 挂载在世界上，定义全局规则与环境（重生、战斗规则、天空、刷怪、存档等）。（本类 18 个）

<a id="背包展示平台道具仓库"></a>
## 背包展示平台道具仓库

> 为世界添加背包平台页签规则，可配置背包分类显示。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleBackPackPlatformTab`　·　**英文名**：Inventory Display Stand Prop Storage

<a id="属性"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 背包展示平台道具仓库 | 布尔 | false |   |   | `backPackPlatformTab` |
| 可提取仓库道具到背包 | 布尔 | false |   |   | `backPackWithdrawToBackpack` |
| 可从蓝图背包复印蓝图 | 布尔 | false |   |   | `blueprintCopy` |

---

<a id="场景ui"></a>
## 场景UI

> 为世界添加场景 UI 规则，可配置场景界面显示。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleSceneUI`　·　**英文名**：Scene UI

<a id="属性-1"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 名称显示 | 枚举 | `71` |   | 枚举: `WorldRuleSceneUI.displayNameType` | `showName` |
| 显示伤害数值 | 布尔 | true |   |   | `showDamage` |
| 血条显示 | 布尔 | true |   |   | `showBloodBar` |

<a id="枚举定义"></a>
### 枚举定义

**`displayNameType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `All` | 71 | 所有人可见 |
| `Friendly` | 72 | 仅己方队伍可见 |
| `None` | 74 | 全部不可见 |
| `Enemy` | 73 | 仅敌方队伍可见 |

---

<a id="城市生成"></a>
## 城市生成

> 为世界或玩家提供城镇查找与生成相关能力，可配置城镇发现范围。

**可挂载对象**：世界　·　**组件ID**：`CityGen`　·　**英文名**：Town generation

<a id="属性-2"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 分组(界面) |   |   |   | `resetDefaultCity` |
| Custom town configuration | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `citys` |
| 官方城镇生成 | 布尔 | false |   |   | `generateOfficialCity` |
| 官方城镇配置 | 数组/列表 | 见下方说明 |   | 元素类型: 自定义结构; 最多10项 | `officialCitys` |
| 转编辑后返回出生点 | 布尔 | true |   |   | `isTpBack` |
| 开局显示城镇 | 布尔 | true |   |   | `isFind` |
| 显示范围 | 数值 | `800` | 1 ~ 3200 |   | `findRange` |

<a id="子结构-citys"></a>
#### 子结构：`citys`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 城镇样式 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多10项 | `builds` |
| 城镇出现概率 | 数值 | `100` | 1 ~ 100 |   | `probability` |
| 城镇横向间隔 | 数值 | `400` | 200 ~ 10000 |   | `cityInvX` |
| 城镇纵向间隔 | 数值 | `400` | 200 ~ 10000 |   | `cityInvZ` |
| 地形顶部填充 | 方块 | `100` |   |   | `topBlock` |
| 地形底部填充 | 方块 | `101` |   |   | `bottomBlock` |
| 可刷新城镇的地形 | 数组/列表 |   |   | 元素类型: 地形类型; 最多80项 | `biomeType` |

<a id="子结构-citys-builds"></a>
##### 子结构：`citys.builds`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 装饰物 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多100项 | `decorVbp` |
| 中心建筑蓝图 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多10项 | `centerBuildVbp` |
| 道路宽度 | 数值 | `8` | 1 ~ 100 |   | `roadWidth` |
| 十字路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `crossroadsVbp` |
| 直线路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `straightRoadVbp` |
| T字路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `tRoadVbp` |
| 装饰物上限 | 数值 | `10` | 0 ~ 999 |   | `decorVbpNum` |
| 右转弯路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `turnRoadVbp` |
| 城镇宽度 | 数值 | `100` | 50 ~ 2000 |   | `buildWidth` |
| 房屋建筑上限 | 数值 | `50` | 1 ~ 999 |   | `buildMaxNum` |
| 房屋建筑 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多100项 | `buildVbp` |
| 城镇长度 | 数值 | `100` | 50 ~ 2000 |   | `buildLength` |

<a id="子结构-citys-builds-decorvbp"></a>
###### 子结构：`citys.builds.decorVbp`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 蓝图 | 蓝图 |   |   |   | `vbp` |

> **内部字段（2，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `sizeZ` | 数值 | `-1` |
> | `sizeX` | 数值 | `-1` |

<a id="子结构-citys-builds-centerbuildvbp"></a>
###### 子结构：`citys.builds.centerBuildVbp`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 蓝图 | 蓝图 |   |   |   | `vbp` |

> **内部字段（2，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `sizeZ` | 数值 | `-1` |
> | `sizeX` | 数值 | `-1` |

<a id="子结构-citys-builds-buildvbp"></a>
###### 子结构：`citys.builds.buildVbp`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 房屋建筑上限 | 数值 | `10` | 0 ~ |   | `max` |
| 蓝图 | 蓝图 |   |   |   | `vbp` |

> **内部字段（2，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `sizeZ` | 数值 | `-1` |
> | `sizeX` | 数值 | `-1` |

<a id="子结构-officialcitys"></a>
#### 子结构：`officialCitys`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 城镇样式 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多10项 | `builds` |
| 城镇出现概率 | 数值 | `100` | 1 ~ 100 |   | `probability` |
| 城镇横向间隔 | 数值 | `400` | 200 ~ 10000 |   | `cityInvX` |
| 城镇纵向间隔 | 数值 | `400` | 200 ~ 10000 |   | `cityInvZ` |
| 地形顶部填充 | 方块 | `100` |   |   | `topBlock` |
| 地形底部填充 | 方块 | `101` |   |   | `bottomBlock` |
| 可刷新城镇的地形 | 数组/列表 |   |   | 元素类型: 地形类型; 最多80项 | `biomeType` |

<a id="子结构-officialcitys-builds"></a>
##### 子结构：`officialCitys.builds`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 装饰物 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多100项 | `decorVbp` |
| 中心建筑蓝图 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多10项 | `centerBuildVbp` |
| 道路宽度 | 数值 | `8` | 1 ~ 100 |   | `roadWidth` |
| 十字路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `crossroadsVbp` |
| 直线路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `straightRoadVbp` |
| T字路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `tRoadVbp` |
| 装饰物上限 | 数值 | `10` | 0 ~ 999 |   | `decorVbpNum` |
| 右转弯路 | 数组/列表 |   |   | 元素类型: 蓝图; 最多10项 | `turnRoadVbp` |
| 城镇宽度 | 数值 | `100` | 50 ~ 2000 |   | `buildWidth` |
| 房屋建筑上限 | 数值 | `50` | 1 ~ 999 |   | `buildMaxNum` |
| 房屋建筑 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多100项 | `buildVbp` |
| 城镇长度 | 数值 | `100` | 50 ~ 2000 |   | `buildLength` |

<a id="子结构-officialcitys-builds-decorvbp"></a>
###### 子结构：`officialCitys.builds.decorVbp`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 蓝图 | 蓝图 |   |   |   | `vbp` |

> **内部字段（2，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `sizeZ` | 数值 | `-1` |
> | `sizeX` | 数值 | `-1` |

<a id="子结构-officialcitys-builds-centerbuildvbp"></a>
###### 子结构：`officialCitys.builds.centerBuildVbp`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 蓝图 | 蓝图 |   |   |   | `vbp` |

> **内部字段（2，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `sizeZ` | 数值 | `-1` |
> | `sizeX` | 数值 | `-1` |

<a id="子结构-officialcitys-builds-buildvbp"></a>
###### 子结构：`officialCitys.builds.buildVbp`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 房屋建筑上限 | 数值 | `10` | 0 ~ |   | `max` |
| 蓝图 | 蓝图 |   |   |   | `vbp` |

> **内部字段（2，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `sizeZ` | 数值 | `-1` |
> | `sizeX` | 数值 | `-1` |

<a id="方法-接口"></a>
### 方法 / 接口

- `FindCity(玩家, 数值)` — 查找城镇：为指定玩家查找附近城镇。
  - 参数1 玩家：玩家对象或玩家ID。
  - 参数2 数值：查找范围，单位为方块格子数，需大于 0。
  - 返回 布尔：返回是否成功发起城镇查找，参数无效或范围小于等于 0 时返回 false。

---

<a id="基础环境"></a>
## 基础环境

> 为世界添加基础环境规则，可配置时间、天气等基础设置。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleBaseSetting`　·　**英文名**：Base Environment

<a id="属性-3"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 重力倍数 | 数值 | `1` | 0.1 ~ 10 |   | `gravity` |
| 温度系统 | 布尔 | false |   |   | `temperature` |
| 时间流逝倍数 | 数值 | `1` | 1 ~ 100 |   | `timeSpeed` |
| 当前时间 | 数值 | `8` | 0 ~ 23 |   | `curTime` |
| 是否生成雪块 | 布尔 | true |   |   | `isCreateSnow` |
| 天气 | 枚举 | `10` |   | 枚举: `WorldRuleBaseSetting.WeatherType` | `weather` |
| 时间锁定 | 布尔 | true |   |   | `timeLocked` |

<a id="枚举定义-1"></a>
### 枚举定义

**`WeatherType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Sandstorm` | 109 | 沙尘暴 |
| `Sunny` | 10 | 晴天 |
| `Rainy` | 11 | 雨天 |
| `Thunderstorm` | 97 | 雷暴 |
| `Snowy` | 108 | 下雪 |
| `Rainstorm` | 110 | 暴风雨 |
| `Snowstorm` | 111 | 暴风雪 |
| `Bad` | 107 | 恶劣天气 |
| `Random` | 60 | 随机天气 |

---

<a id="开局设定"></a>
## 开局设定

> 为世界添加开局规则，可配置初始模式和开局参数。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleStartMode`　·　**英文名**：World Spawn Settings

<a id="属性-4"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 自定义人数 | 数值 | `6` | 2 ~ 40 |   | `playerLimitNum` |
| 经验模式 | 枚举 | `0` |   | 枚举: `WorldRuleStartMode.levelModeTypeEnum` | `levelModeType` |
| 默认角色 | 玩家类型 | `template_player` |   |   | `defaultPlayer` |
| 房间人数 | 枚举 | `1` |   | 枚举: `WorldRuleStartMode.playerLimitTypeEnum` | `playerLimitType` |
| 开启方式 | 枚举 | `70` |   | 枚举: `WorldRuleStartMode.displayNameType` | `startMode` |
| 中途加入游戏 | 布尔 | true |   |   | `midwayJoin` |
| 开局倒计时 | 数值 | `3` | 1 ~ 100 |   | `countDown` |
| 开启需求人数 | 数值 | `1` | 1 ~ 40 |   | `startPlayers` |

<a id="枚举定义-2"></a>
### 枚举定义

**`playerLimitTypeEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Custom` | 3 | 自定义人数 |
| `SystemRecommend` | 1 | 系统推荐 |

**`levelModeTypeEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `None` | -1 | 无 |
| `StarMode` | 0 | 星星模式 |
| `MoneyMode` | 2 | 货币模式 |

**`displayNameType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Host` | 30 | 房主开启 |
| `Auto` | 70 | 直接开启 |
| `Number` | 31 | 达到人数开启 |

---

<a id="模组设置"></a>
## 模组设置

> 为世界添加资源导入规则，可配置资源导入相关设置。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleModImportSetting`　·　**英文名**：Mod Settings

<a id="属性-5"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 允许模组导入 | 布尔 | false |   |   | `modImport` |

---

<a id="生成建筑"></a>
## 生成建筑

> 为世界添加建筑生成规则，可配置建筑生成内容。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleBuildingGen`　·　**英文名**：Generate Structure

<a id="属性-6"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 冰原村庄 | 布尔 | true |   |   | `IceFieldVillageGen` |
| 海边村庄 | 布尔 | true |   |   | `FishingVillageGen` |
| 沙漠村庄 | 布尔 | true |   |   | `DesertVillageGen` |
| 冰原小屋 | 布尔 | true |   |   | `IceFieldHouseGen` |
| 沙漠小屋 | 布尔 | true |   |   | `DesertHouseGen` |
| 出生点小屋 | 布尔 | true |   |   | `RookieHouseGen` |

---

<a id="生成生物"></a>
## 生成生物

> 为世界添加生物生成规则，可配置生物刷新和生成内容。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleMobGen`　·　**英文名**：Spawn Entity

<a id="属性-7"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 自动生成稀有动物 | 布尔 | true |   |   | `rareGen` |
| 自动生成水生动物 | 布尔 | true |   |   | `waterGen` |
| 自动生成怪物 | 布尔 | true |   |   | `hostileGen` |
| 自动生成三栖动物 | 布尔 | true |   |   | `trixenieGen` |
| 超视野时随机清除生物 | 布尔 | true |   |   | `autoRandomClear` |
| 自动生成动物 | 布尔 | true |   |   | `animalGen` |
| 自动生成飞行动物 | 布尔 | true |   |   | `flyGen` |
| 自动生成常见动物 | 布尔 | true |   |   | `passiveGen` |

---

<a id="声音"></a>
## 声音

> 为世界添加声音规则，可配置背景音乐和环境音效。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleSound`　·　**英文名**：Sound

<a id="属性-8"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 背景音乐 | 枚举 | `9` |   | 枚举: `WorldRuleSound.backgroundMusicType` | `backgroundMusic` |
| 音乐播放器 | 布尔 | false |   |   | `musicPlayer` |
| 空间语音 | 布尔 | false |   |   | `spaceVoice` |
| 从某格开始衰减 | 数值 | `10` | 1 ~ 100 |   | `attenuationGrid` |
| 每格衰减比例 | 枚举 | `10` |   | 枚举: `WorldRuleSound.ratioPec` | `attenuationRatio` |
| 玩家脚步 | 布尔 | true |   |   | `stepSound` |
| 音效 | 分组(界面) |   |   |   | `soundEffect` |
| 生物 | 布尔 | true |   |   | `mobSound` |
| 玩家受击 | 布尔 | true |   |   | `hurtSound` |

<a id="枚举定义-3"></a>
### 枚举定义

**`ratioPec`**

| 选项 | 值 | 含义 |
|---|---|---|
| `pec10` | 10 | 10% |
| `pec25` | 25 | 25% |
| `pec100` | 100 | 100% |
| `pec1` | 1 | 1% |
| `pec50` | 50 | 50% |
| `pec5` | 5 | 5% |

**`backgroundMusicType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Chinese` | 51 | 中国风 |
| `Lonely` | 53 | 孤独上帝 |
| `Decrypt` | 54 | 解密氛围 |
| `Soccer` | 56 | 足球场 |
| `Fight` | 52 | 战斗 |
| `Speed` | 49 | 加速世界 |
| `Default` | 9 | 默认音乐 |
| `None` | 48 | 无音乐 |
| `Explode` | 55 | 爆炸 |
| `Clever` | 50 | 古灵精怪 |

---

<a id="数据保存"></a>
## 数据保存

> 为世界添加数据保存规则，可配置存档和持久化数据。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleSaveData`　·　**英文名**：Data Saving

<a id="属性-9"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 详细设置 | 多选项 | 见下方说明 |   |   | `savePlayerData` |

---

<a id="特殊设定"></a>
## 特殊设定

> 为世界添加特殊设定规则，可配置特殊玩法开关。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleSpecialSetting`　·　**英文名**：Special Settings

<a id="属性-10"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 虚空之夜 | 布尔 | true |   |   | `voidNight` |
| 坐骑宠物 | 布尔 | true |   |   | `callRider` |
| 冒险任务 | 布尔 | true |   |   | `adventureTaskSwitch` |
| 武器皮肤加成 | 布尔 | true |   |   | `playerWeaponSkin` |
| 允许特长生效 | 布尔 | true |   |   | `playerRoleSpecial` |
| 科技树 | 布尔 | true |   |   | `technologyTree` |

---

<a id="天空盒"></a>
## 天空盒

> 为世界添加天空盒规则，可配置天空盒和环境表现。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleSkybox`　·　**英文名**：Environment

<a id="属性-11"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 环境设置 | 天空盒 | `0` |   |   | `skybox` |
| 滤镜设置 | 天空盒滤镜 | `0` |   |   | `filter` |

---

<a id="物理设定"></a>
## 物理设定

> 为世界添加物理设定规则，可配置全局物理参数。

**可挂载对象**：世界　·　**组件ID**：`WorldRulePhysicalSetting`　·　**英文名**：Physics Rules

<a id="属性-12"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 玩家间碰撞 | 布尔 | true |   |   | `playerCollision` |

---

<a id="云服设定"></a>
## 云服设定

> 为世界添加云服设定规则，可配置云服相关开关。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleCloudSetting`　·　**英文名**：Game Mode

<a id="属性-13"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 游戏类型 | 枚举 | `2` |   | 枚举: `WorldRuleCloudSetting.GameModeType` | `gameMode` |
| 允许单人模式游玩 | 布尔 | true |   |   | `singlePlay` |
| 允许创建私人云服 | 布尔 | true |   |   | `privateCloud` |

<a id="枚举定义-4"></a>
### 枚举定义

**`GameModeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Custom` | 2 | 普通游戏 |
| `Cloud` | 1 | 云服游戏 |

---

<a id="战斗设定"></a>
## 战斗设定

> 为世界添加战斗设定规则，可配置战斗相关全局参数。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleFightSetting`　·　**英文名**：Combat Rules

<a id="属性-14"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 新版战斗 | 布尔 | false |   |   | `comboAttack` |
| 受击保护 | 布尔 | true |   |   | `gameBeHurt` |
| 攻击模式 | 枚举 | `59` |   | 枚举: `WorldRuleFightSetting.attackModeType` | `playerAttackMode` |
| 击退 | 布尔 | true |   |   | `gameKnockBack` |
| 多人动作 | 布尔 | true |   |   | `socialActions` |
| 防御公式 | 枚举 | `121` |   | 枚举: `WorldRuleFightSetting.defenseFormulaType` | `defenseFormula` |
| 跟随动作 | 布尔 | true |   |   | `socialSubAct1` |

<a id="枚举定义-5"></a>
### 枚举定义

**`attackModeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Forbid` | 58 | 禁止攻击玩家 |
| `All` | 57 | 自由攻击 |
| `Team` | 59 | 队伍间攻击 |

**`defenseFormulaType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Mulitplication` | 121 | 乘法公式 |
| `Division` | 122 | 除法公式 |

---

<a id="重生设定"></a>
## 重生设定

> 为世界添加重生规则，可配置玩家重生位置和方式。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleRebirth`　·　**英文名**：Respawn Settings

<a id="属性-15"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 重生时间 | 数值 | `0` | 0 ~ 320 |   | `rebirthTime` |
| 重生方式 | 枚举 | `72` |   | 枚举: `WorldRuleRebirth.rebirthModeType` | `rebirthMode` |
| 重生保护 | 数值 | `5` | 1 ~ 99 |   | `rebirthInvulnerable` |
| 继续探险花费 | 枚举 | `0` |   | 枚举: `WorldRuleRebirth.rebirthCostModeType` | `rebirthCostMode` |
| 玩家战败后 | 枚举 | `67` |   | 枚举: `WorldRuleRebirth.deathDropModeType` | `rebirthDrops` |

<a id="枚举定义-6"></a>
### 枚举定义

**`deathDropModeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `DropPack` | 112 | 掉落包裹 |
| `ClearBag` | 68 | 清空背包 |
| `Normal` | 67 | 正常掉落 |
| `KeepItems` | 69 | 保留物品 |
| `DropBox` | 94 | 掉落箱子 |

**`rebirthModeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Manual` | 72 | 手动重生 |
| `Auto` | 71 | 自动重生 |

**`rebirthCostModeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Increase` | 1 | 递增 |
| `Same` | 0 | 不递增 |

---

<a id="重置地图"></a>
## 重置地图

> 为世界添加重置地图规则，可配置地图重置条件。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleResetMap`　·　**英文名**：Map Reset

<a id="属性-16"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 重置地图 | 布尔 | true |   |   | `resetMap` |

---

<a id="hud-界面"></a>
## HUD 界面

> 为世界添加 HUD UI 规则，可配置 HUD 显示内容。

**可挂载对象**：世界　·　**组件ID**：`WorldRuleHUDUI`　·　**英文名**：HUD Interface

<a id="属性-17"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 小地图显示玩家 | 枚举 | `0` |   | 枚举: `WorldRuleHUDUI.MapPlayerShowType` | `mapPlayerShowType` |
| 玩家显示 | 枚举 | `0` |   | 枚举: `WorldRuleHUDUI.MapPlayerIconType` | `mapPlayerIconType` |
| 地图点击 | 枚举 | `0` |   | 枚举: `WorldRuleHUDUI.MapIconClickType` | `mapIconClickType` |
| PC端准星 | 布尔 | true |   |   | `showSight` |
| 击败播报 | 布尔 | true |   |   | `killNotify` |

<a id="枚举定义-7"></a>
### 枚举定义

**`MapIconClickType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `None` | 0 | 无效果 |
| `TriggerEvent` | 1 | 响应事件 |

**`MapPlayerIconType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `PlayerIcon` | 1 | 玩家头像 |
| `Point` | 0 | 小绿点 |

**`MapPlayerShowType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `All` | 0 | 全部可见 |
| `SameTeam` | 2 | 仅同队伍可见 |
| `None` | 1 | 无效果 |

---

<a id="方块组件"></a>
# 方块组件

> 挂载在方块上，定义方块的外观、材质、碰撞与放置等基础玩法行为。（本类 5 个）

<a id="道具特效"></a>
## 道具特效

> 为 道具添加特效编辑能力，可配置使用或展示时的特效。

**可挂载对象**：道具、方块　·　**组件ID**：`ItemEffect`　·　**英文名**：Held Effect Component

<a id="属性-18"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 手持特效 | 特效 | `1020` |   |   | `effectId` |
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `position` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `rotation` |
| 是否循环 | 布尔 | true |   |   | `isLoop` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `scale` |

---

<a id="方块"></a>
## 方块

> 为 方块添加基础编辑能力，可配置方块基础属性。

**可挂载对象**：方块　·　**组件ID**：`BlockEdit`　·　**英文名**：Block

<a id="属性-19"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| copyid | 数值 | `0` |   |   | `copyid` |
| triggerType | 数值 | `0` |   |   | `triggerType` |
| 碰撞盒 | 分组(界面) |   |   |   | `colliderShapeEnter` |
| 工具等级 | 枚举 | `1` |   | 枚举: `BlockEdit.ToolLevel` | `toolLevel` |
| 放置设置 | 分组(界面) |   |   |   | `placeSetting` |
| 阻挡水流 | 枚举 | `1` |   | 枚举: `BlockEdit.BlockFlowType` | `blockFlow` |
| 碰撞盒 | 枚举 | `0` |   | 枚举: `BlockEdit.ColliderShape` | `colliderShape` |
| 重力影响方式 | 枚举 | `0` |   | 枚举: `BlockEdit.GravityEffectType` | `gravityEffect` |
| 推动标识 | 枚举 | `0` |   | 枚举: `BlockEdit.PushFlagType` | `pushFlag` |
| 爆炸抗性 | 数值 | `0` | -1 ~ 500 |   | `antiexplode` |
| 颜色设置 | 颜色 | `{"r":255,"g":255,"b":255,"a":255}` |   |   | `overlayColor` |
| 硬度 | 数值 | `0` | -1 ~ 200 |   | `hardness` |
| 染色 | 布尔 | false |   |   | `enableOverlayColor` |
| 滑行惯性 | 数值 | `0` | 0 ~ 3 |   | `slipperiness` |
| 多格方块 | 分组(界面) |   |   |   | `multiblock` |
| 燃烧速度 | 数值 | `0` | 0 ~ 50 |   | `burnspeed` |
| 碰撞盒大小 | 三维向量 | `{"z":1,"x":1,"y":1}` |   |   | `boxSize` |
| 中心位置 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `boxCenter` |
| 小地图颜色 | 颜色 | `{"r":255,"g":255,"b":255,"a":255}` |   |   | `miniColor` |
| 光源亮度 | 数值 | `0` | 0 ~ 15 |   | `lightsrc` |
| 名字 | 字符串 | `方块预制` |   |   | `name` |
| 光源颜色(内) | 颜色 | `{"r":255,"g":255,"b":255,"a":255}` |   |   | `blockLightColor` |
| 预设材质(内) | 枚举 | `0` |   | 枚举: `BlockEdit.DrawType` | `drawType` |
| 光衰减 | 数值 | `0` | 0 ~ 15 |   | `lightAtten` |
| 容器(内) | 布尔 | false |   |   | `enableContainer` |
| 掉落设置 | 布尔 | true |   |   | `enabledrops` |
| 掉落经验概率 | 数值 | `0` | 0 ~ 100 |   | `mineExpOdds` |
| collide | 布尔 | false |   |   | `enablecollide` |
| 碰撞大小 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `collideSize` |
| 工具不对掉落 | 数值 | `0` |   |   | `handMineDrop` |
| 工具不对掉落概率 | 数值 | `0` | 0 ~ 100 |   | `handMineProb` |
| 精确掉落 | 数值 | `0` |   |   | `preciseDrop` |
| 掉落经验 | 数值 | `0` | 0 ~ 100 |   | `mineExp` |
| 重置模型(内) | 布尔 | false |   |   | `resetmodel` |
| 占位范围 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `multisize` |
| 是否排除水(内) | 布尔 | false |   |   | `converWater` |
| LOD(内) | 枚举 | `0` |   | 枚举: `BlockEdit.LodType` | `LOD` |
| 是否为植物 | 布尔 | false |   |   | `cropsSign` |
| 同ID交互类型(内) | 枚举 | `0` |   | 枚举: `BlockEdit.InteractSwitch` | `interactSwitch` |
| 碰撞类型 | 枚举 | `1` |   | 枚举: `BlockEdit.ColliderType` | `moveCollide` |
| 移动交互方式(内) | 枚举 | `0` |   | 枚举: `BlockEdit.InteractType` | `interactType` |
| 碰撞模式 | 枚举 | `0` |   | 枚举: `BlockEdit.ColliderModeSelect` | `colliderModeSelect` |
| 是否可点击 | 布尔 | true |   |   | `clickCollide` |
| 被投掷物击碎 | 布尔 | false |   |   | `breakable` |
| 碰撞盒 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多8项 | `colliderBoxList` |
| 放置直接替换 | 布尔 | false |   |   | `replaceable` |
| 放置方向 | 枚举 | `0` |   | 枚举: `BlockEdit.PlaceDirType` | `placeDir` |
| 燃烧几率 | 数值 | `0` | 0 ~ 100 |   | `catchfire` |
| 采集工具 | 枚举 | `0` |   | 枚举: `BlockEdit.MineToolType` | `mineTool` |
| 常规掉落 | 数值 | `0` |   |   | `toolMineDrop1` |
| 常规掉落概率 | 数值 | `0` | 0 ~ 100 |   | `toolMineProb1` |
|   | 字符串 | `` |   |   | `lastModelName` |
| 物理碰撞(内) | 枚举 | `3` |   | 枚举: `BlockEdit.PhyCollideType` | `phyCollide` |

<a id="子结构-colliderboxlist"></a>
#### 子结构：`colliderBoxList`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 碰撞盒类型 | 枚举 | `0` |   | 枚举: `BlockEdit.ColliderBoxType` | `boxtype` |
| 方块状态枚举 | 数值 | `0` |   |   | `index` |
| 碰撞盒 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多8项 | `colliderBoxList` |

<a id="子结构-colliderboxlist-colliderboxlist"></a>
##### 子结构：`colliderBoxList.colliderBoxList`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 碰撞盒大小 | 三维向量 | `{"z":1,"x":1,"y":1}` |   |   | `size` |
| 中心点 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `center` |

<a id="枚举定义-8"></a>
### 枚举定义

**`PlaceDirType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Null` | 0 | 不影响 |
| `DirXZ` | 3 | 四方向 |
| `DirXYZ` | 4 | 上下各四方向 |

**`PhyCollideType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Null` | 0 | 不影响 |
| `Full` | 1 | 满1格 |
| `FromData` | 6 | FromData |
| `Half` | 2 | 不满1格 |
| `Door` | 3 | 自定义 |

**`BlockFlowType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Status2` | 1 | 阻挡 |
| `Status1` | 0 | 不阻挡 |

**`ToolLevel`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Level4` | 4 | 钛金 |
| `Level5` | 5 | 钨金 |
| `Level2` | 2 | 黄铜 |
| `Level1` | 1 | 石头 |
| `Level3` | 3 | 秘银 |

**`GravityEffectType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `SameMaterial` | 3 | 花草会破坏 |
| `Null` | 0 | 不影响 |

**`MineToolType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Null` | 0 | 不影响 |
| `Axe` | 1 | 斧 |
| `Harrow` | 4 | 耙 |
| `Pickax` | 2 | 镐 |
| `Shovel` | 3 | 铲 |

**`LodType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Lod3` | 3 | 3 |
| `Lod4` | 4 | 4 |
| `Lod0` | 0 | 0 |
| `Lod1` | 1 | 1 |
| `Lod2` | 2 | 2 |

**`InteractType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `ClickAndUseBtn` | 2 | 点击+使用按钮 |
| `Click` | 0 | 直接点击 |
| `UseBtn` | 1 | 使用按钮 |

**`ColliderModeSelect`**

| 选项 | 值 | 含义 |
|---|---|---|
| `ChangeLess` | 0 | 单个碰撞盒 |
| `Custom` | 1 | 可切换碰撞盒 |

**`BuiltInType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Chest` | 2 | 箱子 |
| `None` | 0 | 无 |
| `Chair` | 1 | 椅子 |

**`DrawType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `DrawTypeGold` | 29 | 黄金 |
| `DrawTypeLava` | 22 | 熔岩 |
| `DrawTypeXParent` | 3 | 透明 |
| `DrawTypeDefault` | 0 | 默认 |
| `DrawTypeIce` | 28 | 冰晶 |
| `DrawTypeGrass` | 1 | 草 |

**`ColliderState`**

| 选项 | 值 | 含义 |
|---|---|---|
| `SubMesh` | 0 | 子模型数据 |

**`PushFlagType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `CanNot` | 2 | 不能推动 |
| `Can` | 0 | 可推动 |
| `Destroy` | 1 | 推动破坏 |

**`InteractSwitch`**

| 选项 | 值 | 含义 |
|---|---|---|
| `NoInteract` | 0 | 不触发交互 |
| `Interact` | 1 | 触发交互 |

**`ColliderType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Air` | 0 | 空气 |
| `Fluid` | 2 | 液体 |
| `PassBullet` | 3 | 不阻挡投掷物 |
| `ObstructBullet` | 4 | 阻挡投掷物, 不阻挡人物 |
| `Solid` | 1 | 固体 |

**`CoverNeighborType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Null` | 0 | 不影响 |
| `Thickness` | 2 | 根据厚度来定 |
| `SameMaterial` | 3 | 花草会破坏 |
| `Whole` | 1 | 遮挡 |

**`ColliderBoxType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Box` | 0 | 立方体 |

**`ColliderShape`**

| 选项 | 值 | 含义 |
|---|---|---|
| `UseMultiBlock` | 3 | 跟随多格方块 |
| `Box` | 1 | 立方体 |
| `Default` | 0 | 默认 |
| `Mesh` | 2 | 跟随模型 |

---

<a id="方块材质"></a>
## 方块材质

> 为 方块添加材质编辑能力，可配置方块材质和显示效果。

**可挂载对象**：方块　·　**组件ID**：`BlockMaterial`　·　**英文名**：Block

<a id="属性-20"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 方块材质 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多2000项 | `csvArray` |

<a id="子结构-csvarray"></a>
#### 子结构：`csvArray`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|

---

<a id="路障"></a>
## 路障

> 为方块添加路障能力，可配置阻挡和交互表现。

**可挂载对象**：方块　·　**组件ID**：`Roadblock`　·　**英文名**：Roadblock

<a id="属性-21"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|

> **内部字段（1，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `name` | 字符串 | `路障` |

<a id="枚举定义-9"></a>
### 枚举定义

**`ColliderType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Air` | 0 | 0 |
| `Fluid` | 2 | 2 |
| `PassBullet` | 3 | 3 |
| `ObstructBullet` | 4 | 4 |
| `Solid` | 1 | 1 |

---

<a id="箱子填充物"></a>
## 箱子填充物

> 为箱子类方块添加刷新能力，可配置刷新内容和刷新规则。

**可挂载对象**：方块　·　**组件ID**：`BoxRefresh`　·　**英文名**：Chest Loot

<a id="属性-22"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 触发时机 | 枚举 | `1` |   | 枚举: `BoxRefresh.RefreshType` | `refreshType` |
| 刷新次数 | 枚举 | `1` |   | 枚举: `BoxRefresh.RefreshNumType` | `refreshNumType` |
| 刷新次数 | 数值 | `1` | 0 ~ 60000 |   | `refreshNum` |
| 填充物（独立概率） | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多1000项 | `items` |
| 填充物（互斥权重） | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多1000项 | `itemsDisjoint` |
| 触发广播 | 自定义消息 | `` |   |   | `msg` |

<a id="子结构-items"></a>
#### 子结构：`items`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 刷新概率 | 数值 | `100` | 0.1 ~ 100 |   | `probability` |
| 道具类型 | 道具 | `11012` |   |   | `itemId` |
| 数量上限 | 数值 | `1` | 0 ~ |   | `upperLimit` |
| 随机数量 | 分组(界面) |   |   |   | `title` |
| 数量下限 | 数值 | `1` | 0 ~ |   | `lowerLimit` |

<a id="子结构-itemsdisjoint"></a>
#### 子结构：`itemsDisjoint`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 随机数量 | 分组(界面) |   |   |   | `title` |
| 道具类型 | 道具 |   |   |   | `itemId` |
| 数量上限 | 数值 | `1` | 0 ~ |   | `upperLimit` |
| 刷新权重 | 数值 | `100` | 0 ~ 999999 |   | `weight` |
| 数量下限 | 数值 | `1` | 0 ~ |   | `lowerLimit` |

<a id="枚举定义-10"></a>
### 枚举定义

**`RefreshType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `OnEvent` | 2 | 收到广播 |
| `OnBegin` | 1 | 游戏启动后 |

**`RefreshNumType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Infinity` | 2 | 无限 |
| `Finite` | 1 | 有限 |

---

<a id="生物组件"></a>
# 生物组件

> 挂载在生物上，定义生物的基础编辑与行为能力。（本类 3 个）

<a id="骑乘组件"></a>
## 骑乘组件

> 为生物添加骑乘能力，可配置骑乘控制、旋转和可骑乘道具限制。

**可挂载对象**：生物　·　**组件ID**：`Ride`　·　**英文名**：Riding Component

<a id="属性-23"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 骑乘时角色位置 | 分组(界面) |   |   |   | `ridePosSetEnter` |
| 骑乘时角色位置 | 骨骼挂点 | `200` |   |   | `rideBone` |
| 骑乘时允许道具 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `ableItems` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `scale` |
| 道具 | 道具 | `29` |   |   | `useItem` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `rotation` |
| 骑乘时血量相关 | 枚举 | `0` |   | 枚举: `Ride.RidingHpType` | `rideHp` |
| 自由转动 | 布尔 | true |   |   | `isRote` |
| 骑乘时受控制 | 布尔 | true |   |   | `isPlayerContrl` |
| 乘客位置 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `otherInfo` |
| 生物行为 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多20项 | `BTreeArray` |
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `position` |
| 坐骑类型 | 枚举 | `0` |   | 枚举: `Ride.RideMobType` | `rideMobType` |
| 骑乘开关 | 布尔 | true |   |   | `enableRide` |
| 骑乘时禁止道具 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `banItems` |
| 持续时间(秒) | 数值 | `1` | 1 ~ 99999 |   | `tempRideSeconds` |
| 是否切换AI | 布尔 | false |   |   | `rideByAISwitch` |
| 执行间隔时间(秒) | 数值 | `0` | 0 ~ 99999 |   | `aiIntervalSeconds` |
| 执行概率 | 数值 | `100` | 0 ~ 100 |   | `aiExecProb` |
| 执行持续时间(秒) | 数值 | `999` | 1 ~ 99999 |   | `aiExecSeconds` |
| 骑乘条件 | 枚举 | `0` |   | 枚举: `Ride.RidingConditionType` | `ridingConditions` |
| 骑乘时关闭生物AI | 布尔 | true |   |   | `isCloseAi` |
| 骑乘时道具权限 | 枚举 | `0` |   | 枚举: `Ride.RidingItemPermissionType` | `itemPermission` |
| 骑乘条件 | 分组(界面) |   |   |   | `useItemEnter` |
| 使用后消耗 | 布尔 | true |   |   | `isUsing` |
| 驯服后变永久 | 布尔 | false |   |   | `foreverSwitch` |

<a id="子结构-ableitems"></a>
#### 子结构：`ableItems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 骑乘时允许道具 | 道具 | `29` |   |   | `item` |

<a id="子结构-otherinfo"></a>
#### 子结构：`otherInfo`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `position` |
| 骑乘时角色位置 | 骨骼挂点 | `200` |   |   | `rideBone` |
| 自由转动 | 布尔 | true |   |   | `isRote` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `scale` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `rotation` |

<a id="子结构-banitems"></a>
#### 子结构：`banItems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 骑乘时允许道具 | 道具 | `29` |   |   | `item` |

<a id="枚举定义-11"></a>
### 枚举定义

**`RidingHpType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `OneHp` | 1 | 替角色承受伤害 |
| `IndependentCalculation` | 0 | 独立计算血量 |

**`RidingConditionType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `None` | 0 | 无限制 |
| `UseItem` | 1 | 对生物使用道具 |

**`RideMobType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Temporary` | 1 | 临时坐骑 |
| `Forever` | 0 | 永久坐骑 |

**`RidingItemPermissionType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `None` | 0 | 无限制 |
| `BanItem` | 1 | 禁止指定道具 |
| `AbleItem` | 2 | 仅允许指定道具 |

<a id="方法-接口-1"></a>
### 方法 / 接口

- `SetIsPlayerContrl(布尔)` — Set Controlled Allowed：设置骑乘时是否由玩家控制。
  - 参数1 布尔：是否由玩家控制。
- `GetIsRote()` — Get Free Rotation Allowed：获取骑乘时是否允许旋转。
  - 返回 布尔：返回骑乘时是否允许旋转。
- `SetIsRote(布尔)` — Set Free Rotation Allowed：设置骑乘时是否允许旋转。
  - 参数1 布尔：是否允许旋转。
- `GetIsPlayerContrl()` — Get Controlled Allowed：获取骑乘时是否由玩家控制。
  - 返回 布尔：返回是否由玩家控制。

---

<a id="生物"></a>
## 生物

> 为 生物添加基础编辑能力，可配置生物基础属性和行为。

**可挂载对象**：生物　·　**组件ID**：`MonsterEdit`　·　**英文名**：Biology

<a id="属性-24"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 显示 | 布尔 | true |   |   | `showName` |
| 模型 | 生物类型 | `` |   |   | `model` |
| 显示 | 布尔 | true |   |   | `showDesc` |
| 掉落 | 布尔 | false |   |   | `dropped` |
| 产出 | 数值 | `100` | 0 ~ 1200 |   | `levelExp` |
| 生物类型 | 枚举 | `0` |   | 枚举: `MonsterEdit.Type` | `nature` |
| 掉落道具 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多3项 | `droppedItems` |
| 生命值 | 数值 | `100` | 1 ~ 1200 |   | `life` |
| 可以游泳 | 布尔 | false |   |   | `swimming` |
| 背包容量 | 数值 | `100` | 0 ~ 1200 |   | `bagNum` |
| 移动特性 | 分组(界面) |   |   |   | `moveAttributes` |
| 爬天花板 | 布尔 | false |   |   | `goCeiling` |
| 离开阳光去阴影处 | 布尔 | false |   |   | `fleeSun` |
| 寻路避开阳光 | 布尔 | false |   |   | `restrictSun` |
| 寻路避水 | 布尔 | false |   |   | `avoidWater` |
| 飞行 | 布尔 | false |   |   | `canFly` |
| 攻击 | 数值 | `100` | 0 ~ 1200 |   | `attack` |
| 模板id | 数值 | `3100` |   |   | `copyid` |
| 饥饿度 | 数值 | `100` | 0 ~ 1200 |   | `food` |
| 饥饿度消耗 | 数值 | `100` | 0 ~ 1200 |   | `foodReduce` |
| 掉落星星经验 | 数值 | `1` | 1 ~ 1200 |   | `dropExp` |
| 模型大小 | 数值 | `1` | 0.1 ~ 10 |   | `modelScale` |
| 可以通过关闭的门 | 布尔 | false |   |   | `canPassClosedWoodenDoors` |
| 描述： | 字符串 | `` |   |   | `desc` |
| 移动速度 | 数值 | `100` | 1 ~ 1200 |   | `speed` |
| 移动 | 布尔 | false |   |   | `move` |

<a id="子结构-droppeditems"></a>
#### 子结构：`droppedItems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 数值 | `0` |   |   | `droppedOdds` |
| 数量 | 数值 | `0` |   |   | `droppedNumber` |
| 掉落道具 | 道具 | `0` |   |   | `droppedItem` |

<a id="枚举定义-12"></a>
### 枚举定义

**`Type`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Animal` | 1 | 动物 |
| `Monster` | 0 | 怪物 |

---

<a id="ai组件"></a>
## AI组件

> 为生物添加行为树能力，可配置黑板和行为树数据驱动 AI 行为。

**可挂载对象**：生物　·　**组件ID**：`BTree`　·　**英文名**：AI Component

<a id="属性-25"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 生物行为 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多20项 | `BTreeArray` |

---

<a id="玩家-角色组件"></a>
# 玩家/角色组件

> 挂载在玩家或角色上，定义生存、控制、背包等能力。（本类 11 个）

<a id="背包组件"></a>
## 背包组件

> 为对象添加背包能力，可配置背包容量、道具存取和背包页签。

**可挂载对象**：玩家　·　**组件ID**：`BackpackComponent`　·　**英文名**：Backpack

<a id="属性-26"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 交互模式 | 枚举 | `0` |   | 枚举: `BackpackComponent.InteractMode` | `interactMode` |
| 初始装备 | 分组(界面) |   |   |   | `equipItems` |
| Helmet | 道具 | `12201` |   |   | `equipHead` |
| Cuirass | 道具 | `12202` |   |   | `equipBreast` |
| Legguard | 道具 | `12203` |   |   | `equipLeg` |
| Boot | 道具 | `12204` |   |   | `equipShoe` |
| Back (Special) | 道具 | `12205` |   |   | `equipCloak` |
| Initial Hotbar Items | 分组(界面) |   |   |   | `shortcutItemsGroup` |
| Initial Hotbar Items | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多8项 | `shortcutItems` |
| Initial Inventory Items | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多30项 | `backpackItems` |
| Inventory Slot Count | 数值 | `30` |   |   | `backpackGridCount` |
| Initial Inventory Items | 分组(界面) |   |   |   | `backpackItemsGroup` |
| Weapon | 道具 | `12003` |   |   | `equipWeapon` |

> **内部字段（1，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `isInit` | 布尔 | false |

<a id="子结构-shortcutitems"></a>
#### 子结构：`shortcutItems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 道具 | 数值 | `29` |   |   | `item` |
| 数量 | 数值 | `1` | 1 ~ 64 |   | `itemNum` |

<a id="子结构-backpackitems"></a>
#### 子结构：`backpackItems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 道具 | 数值 | `29` |   |   | `item` |
| 数量 | 数值 | `1` | 1 ~ 64 |   | `itemNum` |

<a id="枚举定义-13"></a>
### 枚举定义

**`InteractMode`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Interact` | 0 | 交互模式 |

---

<a id="掉落"></a>
## 掉落

> 为生物添加掉落道具能力，可配置掉落条件、产出和冷却规则。

**可挂载对象**：生物、玩家　·　**组件ID**：`DropItem`　·　**英文名**：Drop

<a id="属性-27"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 掉落经验 | 数值 | `0` | -1 ~ 500 |   | `dropExp` |
| 经验球最小值 | 数值 | `1` | 0 ~ 100 |   | `dropExpBallMin` |
| 经验球最大值 | 数值 | `1` | 0 ~ 100 |   | `dropExpBallMax` |
| 定时掉落 | 布尔 | false |   |   | `timedDropItems` |
| 掉落最小间隔 | 数值 | `100` | 10 ~ 3600 |   | `timedDropMinCD` |
| 掉落最大间隔 | 数值 | `100` | 10 ~ 3600 |   | `timedDropMaxCD` |
| 定时掉落条件 | 枚举 | `0` |   |   | `timedDropCondition` |
| 掉落组 | 数组/列表 | `{}` |   | 元素类型: 自定义结构 | `timedDropGroup` |
| 掉落动作 | 模型动作 | `0` |   |   | `timedDropAnimId` |
| 掉落特效 | 分组(界面) |   |   |   | `timedDropEffectCfg` |
| 掉落音效 | 音效 | `0` |   |   | `timedDropSound` |
| 最小体力百分比 | 数值 | `10` | 10 ~ 60 |   | `timedDropNeedMinStrengthPer` |
| 掉落特效 | 特效 | `` |   |   | `timedDropEffect` |
| 特效偏移 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `timedDropEffectPosition` |
| 特效缩放 | 数值 | `1` | 0.01 ~ 10 |   | `timedDropEffectScale` |
| 特效时长 | 数值 | `1` | 0.01 ~ 10 |   | `timedDropEffectDuration` |
| 交互产出 | 布尔 | false |   |   | `interactionDropItems` |
| 交互道具 | 数组/列表 | `{}` |   | 元素类型: 自定义结构 | `interactionItems` |
| 产出类型 | 枚举 | `0` |   |   | `interactionDropType` |
| 恢复时间类型 | 枚举 | `0` |   |   | `interactionRecoverType` |
| 产出恢复条件 | 枚举 | `0` |   |   | `interactionRecoverCondition` |
| 产出恢复次数 | 数值 | `1` |   |   | `interactionRecoverCount` |
| 交互产出时间 | 数值 | `10` |   |   | `interactionTime` |
| 交互角色动作 | 模型动作 | `0` |   |   | `interactionDropPlayerAnimId` |
| 交互角色第一人称动作 | 模型动作 | `0` |   |   | `interactionPlayerAnimFPSId` |
| 交互生物动作 | 模型动作 | `0` |   |   | `interactionDropMobAnimId` |
| 交互图标 | 图片 | `1001` |   |   | `interactionDropIcon` |
| 交互特效 | 分组(界面) |   |   |   | `interactionDropEffectCfg` |
| 交互音效 | 音效 | `0` |   |   | `interactionDropSound` |
| 产出子模型 | 布尔 | false |   |   | `interactionDropSubModel` |
| 有产出气泡类型 | 枚举 | `0` |   |   | `interactionBubbleType` |
| 无产出气泡类型 | 枚举 | `0` |   |   | `noInteractionBubbleType` |
| 奖励组 | 数组/列表 | `{}` |   | 元素类型: 自定义结构 | `interactionDropGroup` |
| 奖励组 | 数组/列表 | `{}` |   | 元素类型: 自定义结构 | `interactionChangeItemGrop` |
| 产出冷却 | 数值 | `10` | 0 ~ |   | `interactionRecoverCD` |
| 恢复时间 | 数值 | `10` | 0 ~ 23 |   | `interactionRecoverTime` |
| 最小体力值百分比 | 数值 | `10` |   |   | `interactionRecoverStrength` |
| 掉落物品 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `dropItems` |
| 交互特效 | 特效 | `` |   |   | `interactionDropEffect` |
| 特效偏移 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `interactionDropEffectPosition` |
| 特效缩放 | 数值 | `1` | 0.01 ~ 10 |   | `interactionDropEffectScale` |
| 特效时长 | 数值 | `1` | 0.01 ~ 10 |   | `interactionDropEffectDuration` |
| 有产出子模型 | 字符串 | `` |   |   | `interactionDropSubModelNameForYes` |
| 掉落背包道具 | 布尔 | false |   |   | `dropBagItem` |
| ID | 字符串 | `` |   |   | `interactionBubbleId` |
| 组ID | 字符串 | `` |   |   | `interactionBubbleGroupId` |
| ID | 字符串 | `` |   |   | `noInteractionBubbleId` |
| 组ID | 字符串 | `` |   |   | `noInteractionBubbleGroupId` |

> **内部字段（2，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `dropExpOdds` | 数值 | `100` |
> | `levelExp` | 数值 | `0` |

<a id="子结构-timeddropgroup"></a>
#### 子结构：`timedDropGroup`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 掉落概率 | 数值 | `50` | 1 ~ 100 |   | `rate` |
| 掉落道具 | 数组/列表 |   |   | 元素类型: 自定义结构 | `timeDropitems` |

<a id="子结构-timeddropgroup-timedropitems"></a>
##### 子结构：`timedDropGroup.timeDropitems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 掉落方式 | 枚举 | `0` |   |   | `timedDropWay` |
| 最小数量 | 数值 | `1` | 1 ~ 99 |   | `itemMinNum` |
| 方块 | 方块 |   |   |   | `placeBlockId` |
| 道具 | 道具 |   |   |   | `itemId` |
| 最大数量 | 数值 | `1` | 1 ~ 99 |   | `itemMaxNum` |
| 权重 | 数值 | `1` | 1 ~ 99 |   | `weight` |

<a id="子结构-interactionitems"></a>
#### 子结构：`interactionItems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 道具 | 道具 |   |   |   | `itemId` |

<a id="子结构-interactiondropgroup"></a>
#### 子结构：`interactionDropGroup`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 掉落概率 | 数值 | `50` | 1 ~ 100 |   | `rate` |
| 掉落道具 | 数组/列表 |   |   | 元素类型: 自定义结构 | `interactionDropitemsGroup` |

<a id="子结构-interactiondropgroup-interactiondropitemsgroup"></a>
##### 子结构：`interactionDropGroup.interactionDropitemsGroup`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 道具 | 道具 |   |   |   | `itemId` |
| 最小数量 | 数值 | `1` | 1 ~ 99 |   | `itemMinNum` |
| 最大数量 | 数值 | `1` | 1 ~ 99 |   | `itemMaxNum` |
| 权重 | 数值 | `1` | 1 ~ 99 |   | `weight` |

<a id="子结构-interactionchangeitemgrop"></a>
#### 子结构：`interactionChangeItemGrop`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 道具 | 道具 |   |   |   | `itemId` |
| 权重 | 数值 | `1` | 1 ~ 99 |   | `weight` |

<a id="子结构-dropitems"></a>
#### 子结构：`dropItems`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 掉落概率 | 数值 | `100` | -1 ~ 100 |   | `itemOdds` |
| 掉落物 | 数值 | `29` |   |   | `item` |
| 掉落数量 | 数值 | `1` | -1 ~ 64 |   | `itemNum` |

---

<a id="基础状态"></a>
## 基础状态

> 为生物添加基础状态能力，可配置能力组、移动、交互等开关状态。

**可挂载对象**：生物、玩家　·　**组件ID**：`BaseState`　·　**英文名**：Permission Control

<a id="属性-28"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 拾取道具 | 自定义结构 | 见下方说明 |   |   | `pickItemAbility` |
| 丢弃道具 | 自定义结构 | 见下方说明 |   |   | `dropItemAbility` |
| 战斗能力 | 布尔 | true |   |   | `battleGroup` |
| 移动能力 | 布尔 | true |   |   | `moveGroup` |
| 行走 | 自定义结构 | 见下方说明 |   |   | `walkingAbility` |
| 飞行 | 自定义结构 | 见下方说明 |   |   | `flyingAbility` |
| 游泳 | 自定义结构 | 见下方说明 |   |   | `swimmingAbility` |
| 潜行 | 自定义结构 | 见下方说明 |   |   | `sneakingAbility` |
| 疾跑 | 自定义结构 | 见下方说明 |   |   | `sprintingAbility` |
| 跳跃 | 自定义结构 | 见下方说明 |   |   | `jumpingAbility` |
| 方块能力 | 布尔 | true |   |   | `blockGroup` |
| 交互方块 | 自定义结构 | 见下方说明 |   |   | `interactionAbility` |
| 摆放方块 | 自定义结构 | 见下方说明 |   |   | `placeBlockAbility` |
| 破坏方块 | 自定义结构 | 见下方说明 |   |   | `destroyBlocAbility` |
| 道具能力 | 布尔 | true |   |   | `itemGroup` |
| 普通攻击 | 自定义结构 | 见下方说明 |   |   | `normalAttackAbility` |
| 使用道具 | 自定义结构 | 见下方说明 |   |   | `useItemAbility` |

<a id="方法-接口-2"></a>
### 方法 / 接口

- `GetAbilityGroupState(数值)` — 获取能力组开关：获取指定能力组的启用状态。
  - 参数1 数值：能力组编号。
  - 返回 布尔：返回能力组是否开启；未获取到生物对象或参数无效时返回 false。
- `GetAbilityState(数值)` — 获取能力开关：获取指定能力的启用状态。
  - 参数1 数值：能力编号。
  - 返回 布尔：返回能力是否开启；未获取到生物对象或参数无效时返回 false。
- `SetAbilityGroupState(数值, 布尔)` — 设置能力组开关：设置指定能力组的启用状态。
  - 参数1 数值：能力组编号。
  - 参数2 布尔：是否开启能力组。
- `SetAbilityState(数值, 布尔)` — 设置能力开关：设置指定能力的启用状态。
  - 参数1 数值：能力编号。
  - 参数2 布尔：是否开启能力。

---

<a id="碰撞"></a>
## 碰撞

> 为对象添加碰撞能力，可配置碰撞体和碰撞检测相关行为。

**可挂载对象**：生物、玩家　·　**组件ID**：`Collider`　·　**英文名**：Collision box

<a id="属性-29"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 底边边长 | 数值 | `0.6` | 0.1 ~ 10 |   | `width` |
| 高度 | 数值 | `1.8` | 0.1 ~ 10 |   | `height` |
| 半径 | 数值 | `0.6` | 0 ~ 10 |   | `radius` |
| 物理类型 | 枚举 | `0` |   | 枚举: `Collider.ColliderType` | `physicsType` |
| 启用重力 | 布尔 | true |   |   | `isUseGravity` |
| 碰撞盒 | 分组(界面) |   |   |   | `physicShapeEnter` |
| 碰撞盒 | 分组(界面) |   |   |   | `nonePhysicShapeEnter` |
| 碰撞盒 | 枚举 | `2` |   | 枚举: `Collider.PhysicColliderShape` | `physicColliderShape` |
| 碰撞盒 | 枚举 | `1` |   | 枚举: `Collider.NoPhyscColliderShap` | `noPhysicColliderShape` |
| 允许被推动 | 布尔 | true |   |   | `isCanCollide` |

<a id="枚举定义-14"></a>
### 枚举定义

**`PhysicColliderShape`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Capsule` | 2 | 胶囊体 |

**`NoPhyscColliderShap`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Box` | 1 | 立方体 |

**`ColliderType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Controller` | 0 | 角色控制器 |
| `None` | 2 | 基础物理 |
| `Dynamic` | 1 | 动态刚体 |

---

<a id="生存组件"></a>
## 生存组件

> 为生物添加生存能力，可配置体力、饥饿等生存属性。

**可挂载对象**：玩家　·　**组件ID**：`SurviveComponent`　·　**英文名**：Survival

<a id="属性-30"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 体力上限 | 数值 | `100` | 1 ~ 9999 |   | `strenMaxValue` |
| 体力每秒恢复 | 数值 | `1` | 0 ~ 999 |   | `strenRecoverValue` |
| 体力自然消耗量 | 数值 | `1` | 0 ~ 999 |   | `strenNatureCost` |
| 体力自然消耗间隔 | 数值 | `1` | 0 ~ 999 |   | `strenNatureCostInterval` |
| 初始饥饿 | 数值 | `100` | 1 ~ 9999 |   | `hungryBaseValue` |
| 饥饿上限 | 数值 | `100` | 1 ~ 9999 |   | `hungryMaxValue` |
| 氧气 | 布尔 | true |   |   | `oxygenSwitch` |
| 氧气初始值 | 数值 | `10` | 1 ~ 10 |   | `oxygenBaseValue` |
| 氧气最大值 | 数值 | `10` | 1 ~ 10 |   | `oxygenMaxValue` |
| 每秒恢复 | 数值 | `1` | 0 ~ 10 |   | `oxygenRecoveryRate` |
| 氧气每秒消耗 | 数值 | `1` | 0.1 ~ 1.9 |   | `oxygenUseRate` |
| 生存属性 | 枚举 | `2` |   | 枚举: `SurviveComponent.AddAttrType` | `addAttrType` |
| 过低减少生命 | 布尔 | true |   |   | `ableSubHP` |
| 初始体力 | 数值 | `100` | 1 ~ 9999 |   | `strenBaseValue` |

<a id="枚举定义-15"></a>
### 枚举定义

**`AddAttrType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `None` | 0 | 无 |
| `Hungry` | 1 | 饥饿值 |
| `Strenth` | 2 | 体力值 |

---

<a id="生命"></a>
## 生命

> 为对象添加生命值能力，可配置最大生命、当前生命和死亡相关行为。

**可挂载对象**：生物、玩家　·　**组件ID**：`HP`　·　**英文名**：Health

<a id="属性-31"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 当前血量 | 数值 | `100` | ~ 99999999 |   | `hp` |
| 每秒恢复 | 数值 | `0` | ~ 99999999 |   | `recover` |
| 血量上限 | 数值 | `100` | ~ 99999999 |   | `maxHp` |

---

<a id="玩家控制"></a>
## 玩家控制

> 为玩家添加控制能力，用于配置移动、操作和输入相关行为。

**可挂载对象**：玩家　·　**组件ID**：`PlayerController`　·　**英文名**：Player Control

<a id="属性-32"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 准星参考 | 枚举 | `0` |   | 枚举: `PlayerController.CrosshairType` | `crosshair` |
| 角色移动限制 | 枚举 | `0` |   | 枚举: `PlayerController.MoveLimit` | `moveLimit` |
| 视角转动 | 枚举 | `0` |   | 枚举: `PlayerController.ViewMove` | `viewMove` |
| 转动设置 | 枚举 | `0` |   | 枚举: `PlayerController.RoteLimit` | `roteLimit` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":15}` | (向量范围) |   | `relativeRote` |
| 视野 | 数值 | `70` | 0 ~ 100 |   | `view` |
| 相对位置 | 分组(界面) |   |   |   | `relative` |
| 镜头缩进 | 枚举 | `0` |   | 枚举: `PlayerController.ZoomMode` | `zoomMode` |
| 模式 | 枚举 | `0` |   | 枚举: `PlayerController.Mode` | `mode` |
| Allow Perspective Switching | 布尔 | false |   |   | `lockView` |
| 位置 | 三维向量 | `{"z":-166,"x":47,"y":66}` | (向量范围) |   | `relativePos` |
| 默认视角 | 枚举 | `0` |   | 枚举: `PlayerController.ViewType` | `defaultView` |
| 自定义视角 | 分组(界面) |   |   |   | `customView` |
| 基础设置 | 分组(界面) |   |   |   | `baseSet` |
| 摄像机 | 分组(界面) |   |   |   | `cameraSet` |

<a id="枚举定义-16"></a>
### 枚举定义

**`ViewType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `MAINVIEW` | 0 | 主视角 |
| `BACKVIEW` | 1 | 背视角 |
| `FRONTVIEW` | 2 | 正视角 |
| `ACRIONVIEW` | 3 | 动作视角 |
| `OVERLOOKVIEW` | 4 | 俯视角 |
| `CUSTOM_VIEW` | 5 | 自定义视角 |

**`MoveLimit`**

| 选项 | 值 | 含义 |
|---|---|---|
| `ONLY_X` | 1 | 仅左右 |
| `ONLY_Y` | 2 | 仅上下 |
| `ONLY_XY` | 3 | 仅上下左右 |
| `NO_LIMIT` | 0 | 全方向 |

**`CrosshairType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `SCREEN_CENTER` | 0 | 屏幕中央准星 |
| `BODY_EYES` | 1 | 人物面朝方向 |

**`RoteLimit`**

| 选项 | 值 | 含义 |
|---|---|---|
| `ONLY_X` | 1 | 仅左右 |
| `ONLY_Y` | 2 | 仅上下 |
| `NO_LIMIT` | 0 | 全方向 |

**`Mode`**

| 选项 | 值 | 含义 |
|---|---|---|
| `FOLLOWED_CAMERA` | 0 | 跟随人物 |
| `FIXED_CAMERA` | 1 | 自由模式 |

**`ZoomMode`**

| 选项 | 值 | 含义 |
|---|---|---|
| `AUTO_ZOOM_NO` | 0 | 不缩进 |
| `AUTO_ZOOM_YES` | 1 | 碰到方块缩进 |
| `AUTO_ZOOM_NO_AND_XRAY` | 2 | 不缩进角色半透明 |

**`ViewMove`**

| 选项 | 值 | 含义 |
|---|---|---|
| `CAMERA_AND_BODY` | 0 | 视角和人物均转 |
| `NOTHING` | 1 | 视角和人物均不转 |
| `ONLY_BODY` | 2 | 视角不转，人转 |
| `ONLY_CAMERA` | 3 | 视角转，人不转 |

---

<a id="氧气"></a>
## 氧气

> 为对象添加氧气值能力，可配置最大氧气、当前氧气及恢复/消耗速度。

**可挂载对象**：生物、玩家　·　**组件ID**：`Oxygen`　·　**英文名**：Oxygen

<a id="属性-33"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 每秒恢复 | 数值 | `1` | 1 ~ 10 |   | `recoveryRate` |
| 初始值 | 数值 | `10` | 1 ~ 10 |   | `value` |
| 最大值 | 数值 | `10` | 1 ~ 10 |   | `maxValue` |
| 每秒消耗 | 数值 | `1` | 0.1 ~ 1.9 |   | `useRate` |

<a id="方法-接口-3"></a>
### 方法 / 接口

- `GetUseRate()` — 得到氧气值每秒消耗值：获取对象每秒消耗的氧气值。
  - 返回 数值：返回每秒消耗氧气值，未获取到氧气组件时返回 0。
- `SetUseRate(数值)` — 设置氧气值每秒消耗值：设置对象每秒消耗的氧气值。
  - 参数1 数值：每秒消耗氧气值。
- `SetRecoveryRate(数值)` — 设置氧气值每秒恢复值：设置对象每秒恢复的氧气值。
  - 参数1 数值：每秒恢复氧气值。
- `SetMax(数值)` — 设置最大氧气值：设置对象的最大氧气值。
  - 参数1 数值：最大氧气值。
- `GetMax()` — 得到最大氧气值：获取对象的最大氧气值。
  - 返回 数值：返回最大氧气值，未获取到氧气组件时返回 0。
- `SetValue(数值)` — 设置当前氧气值：设置对象的当前氧气值。
  - 参数1 数值：当前氧气值。
- `GetValue()` — 得到当前氧气值：获取对象的当前氧气值。
  - 返回 数值：返回当前氧气值，未获取到氧气组件时返回 0。
- `GetRecoveryRate()` — 得到氧气值每秒恢复值：获取对象每秒恢复的氧气值。
  - 返回 数值：返回每秒恢复氧气值，未获取到氧气组件时返回 0。

---

<a id="移动"></a>
## 移动

> 为生物添加移动能力，可配置行走、奔跑、飞行、跳跃和朝向控制。

**可挂载对象**：生物、玩家　·　**组件ID**：`Move`　·　**英文名**：Move

<a id="属性-34"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 飞行 | 分组(界面) |   |   |   | `enableFly` |
| 绑定动画 | 模型动作 | `` |   |   | `flyAction` |
| 飞行速度 | 数值 | `0` | -1 ~ 500 |   | `flySpeed` |
| 最大飞行高度 | 数值 | `0` | -1 ~ 500 |   | `flyHeight` |
| 游泳 | 分组(界面) |   |   |   | `enableSwim` |
| 绑定动画 | 模型动作 | `100104` |   |   | `swimAction` |
| 游泳速度 | 数值 | `0` | -1 ~ 500 |   | `swimSpeed` |
| 跳跃 | 分组(界面) |   |   |   | `enablejump` |
| 绑定动画 | 模型动作 | `100109` |   |   | `jumpAction` |
| 跳跃力 | 数值 | `40` | -1 ~ 500 |   | `jumpSpeed` |
| 绑定动画 | 模型动作 | `100101` |   |   | `runAction` |
| 行走 | 分组(界面) |   |   |   | `enableWalk` |
| 绑定动画 | 模型动作 | `100101` |   |   | `walkAction` |
| 行走速度 | 数值 | `0` | -1 ~ 500 |   | `walkSpeed` |
| 待机音效 | 音效 | `0` |   |   | `saySound` |
| 脚步音效 | 音效 | `0` |   |   | `stepSound` |
| 疾跑 | 分组(界面) |   |   |   | `enableRun` |
| 疾跑速度 | 数值 | `0` | -1 ~ 500 |   | `runSpeed` |

<a id="方法-接口-4"></a>
### 方法 / 接口

- `TryActorMoveToPos(数值, 数值, 数值, 数值)` — 移动到目标位置：尝试让对象移动到指定位置。
  - 参数1 数值：目标位置 X 坐标。
  - 参数2 数值：目标位置 Y 坐标。
  - 参数3 数值：目标位置 Z 坐标。
  - 参数4 数值：移动速度。
- `TurnToAcor(数值)` — 转向目标对象：让对象转向指定目标对象。
  - 参数1 数值：目标对象 ID。
- `TurntoPos(数值, 数值, 数值)` — 转向目标位置：让对象转向指定目标位置。
  - 参数1 数值：目标位置 X 坐标。
  - 参数2 数值：目标位置 Y 坐标。
  - 参数3 数值：目标位置 Z 坐标。
- `GetFaceYaw()` — 获取对象视角偏移角度：获取对象当前横向视角角度。
  - 返回 数值：返回横向视角角度；未获取到对象时可能返回 nil。
- `TurnFaceYaw(数值)` — 转动对象横向偏移角度：在当前横向视角角度上追加偏移。
  - 参数1 数值：横向角度偏移。
- `SetFaceDir(数值, 数值, 数值)` — 设置对象朝向：设置对象的朝向向量。
  - 参数1 数值：朝向 X 分量。
  - 参数2 数值：朝向 Y 分量。
  - 参数3 数值：朝向 Z 分量。
- `GetFaceDir()` — 获取对象朝向：获取对象当前朝向。
  - 返回 数值：返回对象朝向数据；未获取到对象时可能返回 nil。
- `Jump()` — 跳跃：让对象执行一次跳跃。
- `SetFaceYaw(数值)` — 设置对象视角偏移角度：设置对象的横向视角角度。
  - 参数1 数值：横向视角角度。
- `AppendSpeed(数值, 数值, 数值)` — 给对象附加一个速度：给对象附加一段运动速度。
  - 参数1 数值：X 方向速度。
  - 参数2 数值：Y 方向速度。
  - 参数3 数值：Z 方向速度。
- `TryActorMoveToActor(数值, 数值)` — 移动到目标对象处：尝试让对象移动到目标对象处。
  - 参数1 数值：目标对象 ID。
  - 参数2 数值：移动速度。

---

<a id="战斗"></a>
## 战斗

> 为生物添加战斗能力，可配置攻击、防御、受击和战斗目标规则。

**可挂载对象**：生物、玩家　·　**组件ID**：`Fight`　·　**英文名**：Battle

<a id="属性-35"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 队伍 | 枚举 | `0` |   | 枚举: `Fight.Team` | `team` |
| 视野范围 | 数值 | `100` | 0 ~ 64 |   | `viewDistance` |
| 攻击动画 | 模型动作 | `100105` |   |   | `animationName` |
| 冰抗性 | 数值 | `0` | 0 ~ 1200 |   | `armorIce` |
| 受击动画 | 模型动作 | `100107` |   |   | `hurtAnimation` |
| 攻击距离 | 数值 | `1` | 1 ~ 50 |   | `attackDistance` |
| 死亡音效 | 音效 | `0` |   |   | `deathSound` |
| 死亡动画 | 模型动作 | `100106` |   |   | `deathAnimation` |
| 攻击音效 | 音效 | `0` |   |   | `attackSound` |
| 元素攻击 | 数值 | `0` | 0 ~ 1200 |   | `attackElem` |
| 底边边长 | 数值 | `1` | 0.1 ~ 10 |   | `width` |
| 高度 | 数值 | `1` | 0 ~ 10 |   | `height` |
| 物理防御 | 数值 | `0` | 0 ~ 1200 |   | `defPhysical` |
| 允许被击退 | 布尔 | true |   |   | `canRepelled` |
| 攻击力 | 数值 | `10` | 0 ~ 1200 |   | `attack` |
| 受击盒 | 枚举 | `1` |   | 枚举: `Fight.ColliderShape` | `colliderShape` |
| 受击盒 | 分组(界面) |   |   |   | `colliderShapeEnter` |
| 火攻击 | 数值 | `0` | 0 ~ 1200 |   | `attackFire` |
| 中心位置 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `boxCenter` |
| 击退抗性 | 数值 | `100` | 0 ~ 10000 |   | `repelResist` |
| 毒攻击 | 数值 | `0` | 0 ~ 1200 |   | `attackPoison` |
| 火抗性 | 数值 | `0` | 0 ~ 1200 |   | `armorFire` |
| 受伤音效 | 音效 | `0` |   |   | `hurtSound` |
| 冰攻击 | 数值 | `0` | 0 ~ 1200 |   | `attackIce` |
| 元素防御 | 数值 | `0` | 0 ~ 1200 |   | `defElem` |
| 毒抗性 | 数值 | `0` | 0 ~ 1200 |   | `armorPoison` |

<a id="枚举定义-17"></a>
### 枚举定义

**`Team`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Six` | 3 | 队伍3绿 |
| `Seven` | 4 | 队伍4黄 |
| `Eight` | 5 | 队伍5橙 |
| `Nine` | 6 | 队伍6紫 |
| `One` | 201 | 敌对生物 |
| `Two` | 202 | 中立生物 |
| `Three` | 0 | 无队伍 |
| `Four` | 1 | 队伍1红 |
| `Five` | 2 | 队伍2蓝 |

**`ColliderShape`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Box` | 1 | 立方体 |

**`NoPhyscColliderShap`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Box` | 1 | 立方体 |

**`AnimationName`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Attack` | 0 | 攻击 |

**`AttackMode`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Type0` | 0 | 主动攻击 |
| `Type1` | 1 | 被动攻击 |

---

<a id="状态"></a>
## 状态

> 为对象添加状态能力，可配置并管理附加状态效果。

**可挂载对象**：生物、玩家　·　**组件ID**：`Status`　·　**英文名**：Status

<a id="属性-36"></a>
### 属性

*该组件无可配置属性。*

---

<a id="道具组件"></a>
# 道具组件

> 挂载在道具上，定义道具类型与使用效果（武器、食物、工具、装备等）。（本类 12 个）

<a id="包裹"></a>
## 包裹

> 为 背包道具添加编辑能力，可配置背包容量和规则。

**可挂载对象**：道具　·　**组件ID**：`PackEdit`　·　**英文名**：Lucky Bag

<a id="属性-37"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 消耗道具 | 道具 | `0` |   |   | `iCostItem` |
| 包裹类型 | 枚举 | `0` |   | 枚举: `PackEdit.PackType` | `iPackType` |
| 开启条件 | 布尔 | false |   |   | `canCondition` |
| 需要数量 | 数值 | `1` | 1 ~ 64 |   | `iCostItemNum` |

<a id="枚举定义-18"></a>
### 枚举定义

**`PackType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `FixedOutput` | 0 | 固定产出 |
| `RandomOutput` | 1 | 随机产出 |

---

<a id="弹药-投掷物"></a>
## 弹药/投掷物

> 为 投掷物道具添加编辑能力，可配置投掷物飞行和命中参数。

**可挂载对象**：道具　·　**组件ID**：`ProjectileEdit`　·　**英文名**：Ammo/Projectile

<a id="属性-38"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 触发延迟 | 数值 | `0` | 0 ~ 10 |   | `triggerDelay` |
| 作为投掷物 | 布尔 | false |   |   | `canThrow` |
| 击碎方块 | 布尔 | false |   |   | `bBreak` |
| 高级物理 | 布尔 | false |   |   | `physxSwitch` |
| 物理材质 | 枚举 | `11` |   | 枚举: `ProjectileEdit.PhysicsMaterialType` | `materialID` |
| 受重力影响 | 布尔 | false |   |   | `useGravity` |
| 命中触发效果 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `useEffect` |
| 触发特效 | 特效 | `0` |   |   | `triggerEffect` |
| 触发音效 | 音效 | `0` |   |   | `triggerSound` |
| 质量 | 数值 | `1000` | 300 ~ 10000 |   | `mass` |
| 阻力 | 数值 | `0.1` | 0 ~ 1 |   | `drag` |
| 蓄力时间 | 数值 | `0` | 0 ~ 10 |   | `accumulatorTime` |
| 出手速度 | 数值 | `280` | 0 ~ 2000 |   | `initSpeed` |
| 攻击类型 | 枚举 | `0` |   | 枚举: `ProjectileEdit.AttackType` | `attackType` |
| 伤害类型 | 枚举 | `1` |   | 枚举: `ProjectileEdit.DamageType` | `damageType` |
| 拖尾特效 | 特效 | `0` |   |   | `tailEffect` |
| 重力 | 数值 | `3` | 0 ~ 10 |   | `gravity` |
| 旋转阻力 | 数值 | `0.1` | 0 ~ 1 |   | `angularDrag` |
| 可以拾回 | 布尔 | false |   |   | `pickable` |
| 模型大小 | 数值 | `1` | 0.1 ~ 10 |   | `modelScale` |
| 蓄力模式 | 枚举 | `0` |   | 枚举: `ProjectileEdit.AccumulatorType` | `accumulatorType` |
| 攻击力 | 数值 | `15` | 0 ~ 100 |   | `attackValue` |
| 速度衰减 | 数值 | `0` | -1 ~ 1 |   | `speedDecay` |
| 目标类型 | 枚举 | `3` |   | 枚举: `ProjectileEdit.TriggerCondition` | `triggerCondition` |

<a id="子结构-useeffect"></a>
#### 子结构：`useEffect`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 布尔 | true |   |   | `isEnable` |
|   | 数值 | `0` |   |   | `id` |

<a id="枚举定义-19"></a>
### 枚举定义

**`AccumulatorType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Full` | 1 | 蓄满才能释放 |
| `Normal` | 0 | 普通蓄力 |
| `Noneed` | 2 | 无需蓄力 |

**`AttackType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Shoot` | 0 | 点射 |
| `Boom` | 1 | 爆炸 |

**`TriggerCondition`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Mob` | 1 | 碰撞生物 |
| `No` | 5 | 不触发 |
| `Mob_Block` | 3 | 生物和方块 |
| `Block` | 2 | 碰撞方块 |
| `Soon` | 4 | 出手就触发 |

**`PhysicsMaterialType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `HighElasticity` | 12 | 高弹性的（预设） |
| `NoElasticity` | 13 | 无弹性的（预设） |
| `Rough` | 14 | 粗糙的（预设） |
| `Smooth` | 11 | 光滑的（预设） |

**`DamageType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Ice` | 8 | 冰冻伤害 |
| `Physics` | 1 | 物理伤害 |
| `Poison` | 5 | 毒素伤害 |
| `Ele` | 9 | 元素伤害 |
| `Light` | 7 | 闪电伤害 |
| `Chaotic` | 6 | 混乱伤害 |
| `Fire` | 4 | 燃烧伤害 |

---

<a id="道具"></a>
## 道具

> 为 道具添加基础编辑能力，可配置道具基础属性。

**可挂载对象**：道具　·　**组件ID**：`ItemEdit`　·　**英文名**：Item

<a id="属性-39"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| wieldScale | 数值 | `0.6` | 0.01 ~ 100 |   | `wieldScale` |
| copyid | 数值 | `10100` |   |   | `copyid` |
| 自定义图标 | 布尔 | false |   |   | `customicon` |
| 堆叠数 | 数值 | `64` | 1 ~ 99999 |   | `stackMax` |
| triggerType | 数值 | `0` |   |   | `triggerType` |
| thirdPersonScale | 数值 | `1` | 0.01 ~ 100 |   | `thirdPersonScale` |
| 手持配置版本 | 数值 | `0` |   |   | `handleversion` |
| 手持配置版本 | 数值 | `0` |   |   | `handleTpsVersion` |
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `fpsposition` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `fpsscale` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `fpsrotation` |
| First Person Handheld Transformation | 分组(界面) |   |   |   | `firstPerson` |
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `tpsposition` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `tpsscale` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `tpsrotation` |
| Third Person Handheld Transformation | 分组(界面) |   |   |   | `thirdPerson` |
| Show Hand Model | 布尔 | false |   |   | `showFPSHand` |
| Drop Size | 数值 | `1` | 0.1 ~ 99999 |   | `dropItemSize` |
| 右键使用(内) | 布尔 | false |   |   | `usable` |
| 移动使用类型(内) | 枚举 | `0` |   | 枚举: `ItemEdit.UseType` | `useType` |
| 品质等级(内) | 枚举 | `0` |   | 枚举: `ItemEdit.QualityLevel` | `qualityLevel` |
| 新交互方式(内) | 布尔 | false |   |   | `newOperation` |
| AddSkills | 字符串 | `` |   |   | `addSkills` |
| 描述： | 字符串 | `Item Description` |   |   | `desc` |
| Player Holding Animation | 分组(界面) |   |   |   | `handleAnim` |
| 第一人称动作 | 模型动作 | `` |   |   | `fpsAnim` |
| 第三人称待机 | 模型动作 | `` |   |   | `tpsIdleAnim` |
| 第三人称行走 | 模型动作 | `` |   |   | `tpsWalkAnim` |
| 效果 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `effects` |
| 道具商品类型(内) | 枚举 | `0` |   | 枚举: `ItemEdit.ProductType` | `productType` |
| 图标 | 图片 | `1001` |   |   | `icon` |
| 名字 | 字符串 | `Item` |   |   | `name` |

<a id="子结构-effects"></a>
#### 子结构：`effects`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 布尔 | true |   |   | `isEnable` |
|   | 数值 | `0` |   |   | `id` |

<a id="枚举定义-20"></a>
### 枚举定义

**`UseType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `clickUseButton` | 1 | 点击使用按钮 |
| `clickBlock` | 0 | 点击方块 |

**`QualityLevel`**

| 选项 | 值 | 含义 |
|---|---|---|
| `L5` | 5 | 橙色 |
| `L6` | 6 | 红色 |
| `L7` | 7 | 白金 |
| `L0` | 0 | 无 |
| `L1` | 1 | 浅灰色 |
| `L2` | 2 | 绿色 |
| `L3` | 3 | 蓝色 |
| `L4` | 4 | 紫色 |

**`DropItemEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 1 | 指定实体预制 |
| `first` | 0 | 通用掉落物模板 |

**`ProductType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `BindItem` | 5 | 绑定道具 |
| `Normal` | 0 | 普通道具 |
| `Lottery` | 4 | 抽奖道具 |
| `Advertisement` | 3 | 广告道具 |
| `MiniBean` | 2 | 迷你豆道具 |
| `MiniCoin` | 1 | 迷你币道具 |

---

<a id="工具"></a>
## 工具

> 为 工具道具添加编辑能力，可配置工具类型、效率和使用规则。

**可挂载对象**：道具　·　**组件ID**：`ToolEdit`　·　**英文名**：Tools

<a id="属性-40"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 攻击消耗耐久度 | 数值 | `1` | 0 ~ 9999 |   | `atkDuration` |
| 蓄力时间 | 数值 | `0` | 0 ~ 10 |   | `accumulatorTime` |
| 效率加成 | 数值 | `50` | 0 ~ 32767 |   | `efficiency` |
| 采集消耗耐久度 | 数值 | `1` | 0 ~ 32767 |   | `collectDuration` |
| 修理材料 | 道具 | `0` |   |   | `repairID1` |
| 修理量 | 数值 | `10` | 1 ~ 32767 |   | `repairAmount1` |
| AtkComboSeq | 字符串 | `` |   |   | `atkComboSeq` |
| ComboTimer | 数值 | `1` | 0 ~ 999 |   | `comboTimer` |
| 工具等级 | 数值 | `1` | 1 ~ 5 |   | `level` |
| 工具类型 | 枚举 | `6` |   | 枚举: `ToolEdit.ToolType` | `type` |
| 物理攻击 | 数值 | `10` | 0 ~ 32767 |   | `attack` |
| AttackFire(999) | 数值 | `0` | 0 ~ 32767 |   | `attackFire` |
| AttackPoison(999) | 数值 | `0` | 0 ~ 32767 |   | `attackPoison` |
| AttackWither(999) | 数值 | `0` | 0 ~ 32767 |   | `attackWither` |
| AttackIce(999) | 数值 | `0` | 0 ~ 32767 |   | `attackIce` |
| AttackMagic(999) | 数值 | `0` | 0 ~ 32767 |   | `attackMagic` |
| 耐久度 | 数值 | `50` | 1 ~ 32767 |   | `duration` |

<a id="枚举定义-21"></a>
### 枚举定义

**`ToolType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Shovel` | 3 | 铲子 |
| `Null` | 6 | 无 |
| `Axe` | 1 | 斧头 |
| `Pickaxe` | 2 | 镐 |

---

<a id="弓"></a>
## 弓

> 为 弓类道具添加编辑能力，可配置弓的发射和使用参数。

**可挂载对象**：道具　·　**组件ID**：`BowEdit`　·　**英文名**：Bow

<a id="属性-41"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 初速度加成 | 数值 | `0` | 0 ~ 2 |   | `speedAdd` |
| 元素攻击 | 数值 | `0` | 0 ~ 100 |   | `attackMagic` |
| 物理攻击 | 数值 | `10` | 0 ~ 100 |   | `attack` |
| 燃烧攻击 | 数值 | `0` | 0 ~ 100 |   | `attackFire` |
| 蓄力时间 | 数值 | `0` | 0 ~ 10 |   | `accumulatorTime` |
| 毒素攻击 | 数值 | `0` | 0 ~ 100 |   | `attackPoison` |
| 弹药 | 数值 | `12051` |   |   | `consumeItemID` |
| 消耗数量 | 数值 | `1` | 0 ~ 10 |   | `consumeCount` |
| 冰冻攻击 | 数值 | `0` | 0 ~ 100 |   | `attackIce` |
| 混乱攻击 | 数值 | `0` | 0 ~ 100 |   | `askTypettackWither` |
| 攻击消耗耐久度 | 数值 | `1` | 0 ~ 100 |   | `atkDuration` |

---

<a id="耐久度"></a>
## 耐久度

> 为 道具添加耐久度编辑能力，可配置耐久消耗和上限。

**可挂载对象**：道具　·　**组件ID**：`DurabilityEdit`　·　**英文名**：Durability

<a id="属性-42"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 每个材料修理量 | 数值 | `1` | 1 ~ 9999999 |   | `repairAmount1` |
| 修理道具 | 道具 | `0` |   |   | `repairID1` |
| 耐久度 | 数值 | `100` | 0 ~ 9999999 |   | `duration` |

---

<a id="枪械"></a>
## 枪械

> 为 枪械道具添加编辑能力，可配置射击、弹药和枪械属性。

**可挂载对象**：道具　·　**组件ID**：`GunEdit`　·　**英文名**：Firearm

<a id="属性-43"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 削刃值 | 数值 | `0` | 0 ~ 99999 |   | `touReduce` |
| 伤害 | 分组(界面) |   |   |   | `gDamage` |
| 伤害效果 | 分组(界面) |   |   |   | `damageTitle` |
| 弹药 | 分组(界面) |   |   |   | `gBullet` |
| 弹道 | 分组(界面) |   |   |   | `gTrajectory` |
| 后坐力 | 分组(界面) |   |   |   | `gRecoil` |
| 腰射垂直后座力 | 分组(界面) |   |   |   | `gRecoilTitle1` |
| 瞄准垂直后坐力 | 分组(界面) |   |   |   | `gRecoilTitle2` |
| 后坐力属性 | 分组(界面) |   |   |   | `gRecoilTitle3` |
| 散布 | 分组(界面) |   |   |   | `gSpread` |
| 腰射散布 | 分组(界面) |   |   |   | `hipSpreadTitle` |
| 瞄准散布 | 分组(界面) |   |   |   | `adsSpreadTitle` |
| 角色行为散布倍率 | 分组(界面) |   |   |   | `roleActionTitle` |
| 散布属性 | 分组(界面) |   |   |   | `spreadParamTitle` |
| 散布设置 | 枚举 | `0` |   | 枚举: `GunEdit.SpreadSet` | `hipSpreadSet` |
| 腰射最小角度 | 数值 | `0.05` | 0 ~ 5 |   | `hipSpreadMinNormal` |
| 腰射每发增加角度 | 数值 | `0.04` | 0 ~ 5 |   | `hipSpreadStepNormal` |
| 腰射最大角度 | 数值 | `1.25` | 0 ~ 5 |   | `hipSpreadMaxNormal` |
| 腰射散布形状 | 枚举 | `1` |   | 枚举: `GunEdit.SpreadType` | `hipSpreadTypeNormal` |
| 散布设置 | 枚举 | `0` |   | 枚举: `GunEdit.SpreadSet` | `adsSpreadSet` |
| 瞄准首发散布角度 | 数值 | `0.2` | 0 ~ 5 |   | `adsSpreadMinNormal` |
| 瞄准散布每发增加角度 | 数值 | `0` | 0 ~ 10 |   | `adsSpreadStepNormal` |
| 瞄准散布最大角度 | 数值 | `0.2` | 0 ~ 5 |   | `adsSpreadMaxNormal` |
| 瞄准散射模式 | 枚举 | `1` |   | 枚举: `GunEdit.SpreadType` | `adsSpreadTypeNormal` |
| 准星 | 分组(界面) |   |   |   | `gSight` |
| 准星类型 | 枚举 | `0` |   | 枚举: `GunEdit.SightType` | `sightType` |
| 外观类型 | 枚举 | `0` |   | 枚举: `GunEdit.SightLooksType` | `sightLooksType` |
| 准星模式 | 枚举 | `0` |   | 枚举: `GunEdit.SightMode` | `sightMode` |
| 外观类型 | 枚举 | `{"Offical":{"sort":1,"name":"Official Crosshair"}}` |   | 枚举: `GunEdit.PointLooksType` | `pointLooksType` |
| 长度 | 数值 | `12` | 1 ~ 100 |   | `sightLength` |
| 宽度 | 数值 | `4` | 1 ~ 100 |   | `sightWidth` |
| 轮廓 | 数值 | `1` | 1 ~ 5 |   | `sightSide` |
| 颜色 | 颜色 | `{"r":255,"g":255,"b":255,"a":255}` |   |   | `sightColor` |
| 透明度 | 数值 | `0.8` | 0 ~ 1 |   | `sightAlpha` |
| 选择图片 | 图片 | `1001` |   |   | `sightPic` |
| 最小半径 | 数值 | `10` | 1 ~ 100 |   | `sightRadiusMin` |
| 最大半径 | 数值 | `10` | 1 ~ 999 |   | `sightRadiusMax` |
| 半径 | 数值 | `10` | 1 ~ 100 |   | `pointLength` |
| 轮廓 | 数值 | `1` | 1 ~ 5 |   | `pointSide` |
| 颜色 | 颜色 | `{"r":255,"g":255,"b":255,"a":255}` |   |   | `pointColor` |
| 透明度 | 数值 | `1` | 0 ~ 1 |   | `pointAlpha` |
| 选择图片 | 图片 | `1001` |   |   | `pointPic` |
| 角色持枪行为 | 分组(界面) |   |   |   | `gBehavior` |
| 切换枪械 | 分组(界面) |   |   |   | `gHoldGun` |
| 腰射待机 | 分组(界面) |   |   |   | `gHip` |
| 持枪冲刺 | 分组(界面) |   |   |   | `gHoldRun` |
| 腰射开火 | 分组(界面) |   |   |   | `gHipFire` |
| 瞄准待机 | 分组(界面) |   |   |   | `gAds` |
| 瞄准开火 | 分组(界面) |   |   |   | `gAdsFire` |
| 腰射移动速度 | 数值 | `1` | 0.01 ~ 100 |   | `hipMoveSpeed` |
| 切换枪械行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `equipTime` |
| 瞄准时间 | 数值 | `0.2` | 0.01 ~ 30 |   | `adsSwitchTime` |
| 瞄准手动上膛 | 分组(界面) |   |   |   | `gAdsLoad` |
| 瞄准倍率 | 数值 | `1.5` | 0.1 ~ 10 |   | `scopeMagnification` |
| 瞄准移动速度 | 数值 | `0.75` | 0.01 ~ 10 |   | `adsMoveSpeed` |
| 枪械表现 | 分组(界面) |   |   |   | `gHoldGunTitle2` |
| 切换枪械属性 | 分组(界面) |   |   |   | `gHoldGunTitle3` |
| 弹药 | 道具 | `15003` |   |   | `bulletId` |
| 第一视角 | 分组(界面) |   |   |   | `gHipTitle1` |
| 第三视角 | 分组(界面) |   |   |   | `gHipTitle2` |
| 枪械表现 | 分组(界面) |   |   |   | `gHipTitle3` |
| 腰射属性 | 分组(界面) |   |   |   | `gHipTitle4` |
| 第一视角 | 分组(界面) |   |   |   | `gHoldRunTitle1` |
| 持枪冲刺属性 | 分组(界面) |   |   |   | `gHoldRunTitle2` |
| 第一视角 | 分组(界面) |   |   |   | `gHipFireTitle1` |
| 第三视角 | 分组(界面) |   |   |   | `gHipFireTitle2` |
| 枪械表现 | 分组(界面) |   |   |   | `gHipFireTitle3` |
| 第一视角 | 分组(界面) |   |   |   | `gAdsTitle1` |
| 瞄准属性 | 分组(界面) |   |   |   | `gAdsTitle2` |
| 瞄准中心点修正 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `adsOffset` |
| 第一视角 | 分组(界面) |   |   |   | `gAdsFireTitle1` |
| 第一视角 | 分组(界面) |   |   |   | `gHipReloadTitle1` |
| 第一视角 | 分组(界面) |   |   |   | `gHipReloadTitle1_DanJia` |
| 第三视角 | 分组(界面) |   |   |   | `gHipReloadTitle2` |
| 枪械表现 | 分组(界面) |   |   |   | `gHipReloadTitle3` |
| 枪械表现 | 分组(界面) |   |   |   | `gHipReloadTitle3_DanJia` |
| 换弹属性 | 分组(界面) |   |   |   | `gHipReloadTitle4` |
| 换弹属性 | 分组(界面) |   |   |   | `gHipReloadTitle4_DanJia` |
| 镜头表现 | 分组(界面) |   |   |   | `gHipReloadTitle5` |
| 镜头表现 | 分组(界面) |   |   |   | `gHipReloadTitle5_DanJia` |
| 第一视角 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle1` |
| 第一视角 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle1_DanJia` |
| 第三视角 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle2` |
| 枪械表现 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle3` |
| 枪械表现 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle3_DanJia` |
| 空仓换弹属性 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle4` |
| 空仓换弹属性 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle4_DanJia` |
| 镜头表现 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle5` |
| 镜头表现 | 分组(界面) |   |   |   | `gHipReloadEmptyTitle5_DanJia` |
| 第一视角 | 分组(界面) |   |   |   | `gHipLoadTitle1` |
| 枪械表现 | 分组(界面) |   |   |   | `gHipLoadTitle2` |
| 腰射手动上膛属性 | 分组(界面) |   |   |   | `gHipLoadTitle3` |
| 抛壳特效延迟 | 数值 | `0` | 0 ~ 99 |   | `manualParticlesBulletOutDelay` |
| 第一视角 | 分组(界面) |   |   |   | `gAdsLoadTitle1` |
| 第一视角 | 分组(界面) |   |   |   | `gCheckTitle1` |
| 枪械表现 | 分组(界面) |   |   |   | `gCheckTitle2` |
| 配置文件 | 字符串 | `` |   |   | `config` |
| 射程 | 数值 | `128` | 1 ~ 256 |   | `range` |
| 基础伤害 | 数值 | `30` | 0 ~ 99999 |   | `baseDamage` |
| 爆头伤害倍率 | 数值 | `2` | 0 ~ 99999 |   | `headDamage` |
| 身体伤害倍率 | 数值 | `1` | 0 ~ 99999 |   | `bodyDamage` |
| 穿透率 | 数值 | `1` | 0 ~ 99999 |   | `penetration` |
| 衰减起始距离 | 数值 | `1` | 1 ~ 256 |   | `decayStart` |
| 衰减结束距离 | 数值 | `1` | 1 ~ 256 |   | `decayFinish` |
| 衰减最小值 | 数值 | `1` | 0 ~ 1 |   | `decayMin` |
| 液体衰减系数 | 数值 | `1` | 0.1 ~ 1 |   | `dacayLiquid` |
| 击退距离 | 数值 | `3` | 0 ~ 100 |   | `repelDistance` |
| 击中效果 | 状态(Buff) | `1000003` |   |   | `hittedBuffId` |
| 被击中抬头反馈 | 数值 | `1.5` | 0 ~ 90 |   | `hittedCameraAngle` |
| 弹容量 | 数值 | `30` | 1 ~ 99999 |   | `maxAmmo` |
| 换弹类型 | 枚举 | `0` |   | 枚举: `GunEdit.ReloadType` | `reloadType` |
| 换弹类型 | 枚举 | `0` |   | 枚举: `GunEdit.ReloadType` | `reloadTypeEmpty` |
| 换弹开始行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `reloadPhase1Time` |
| 换弹行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `reloadPhase2Time` |
| 换弹结束行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `reloadPhase3Time` |
| 换弹开始行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `reloadPhase1TimeEmpty` |
| 换弹行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `reloadPhase2TimeEmpty` |
| 换弹结束行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `reloadPhase3TimeEmpty` |
| 上膛行为时间 | 数值 | `1` | 0.1 ~ 99 |   | `chamberingTime` |
| 默认角度值 | 数值 | `0.5` | 0 ~ 90 |   | `hipRecoilAngle` |
| 连发最大角度值 | 数值 | `90` | 0 ~ 90 |   | `hipRecoilAngleMax` |
| 角度值 | 数值 | `0.12` | 0 ~ 90 |   | `adsRecoilAngle` |
| 最大值 | 数值 | `90` | 0 ~ 90 |   | `adsRecoilAngleMax` |
| 后坐力镜头移速 | 数值 | `1.5` | 0.1 ~ 99999 |   | `recoilCameraSpeed` |
| 后坐力散布开始恢复时间 | 数值 | `0.15` | 0.05 ~ 5 |   | `comboResetTime` |
| 垂直恢复速度 | 数值 | `15` | 0 ~ 90 |   | `recoilResetSpeed` |
| 水平恢复速度 | 数值 | `15` | 0 ~ 90 |   | `recoilResetSpeedHorizontal` |
| 腰射最小角度 | 数值 | `0.05` | 0 ~ 90 |   | `hipSpreadMin` |
| 腰射最大角度 | 数值 | `1` | 0 ~ 90 |   | `hipSpreadMax` |
| 腰射每发增加角度 | 数值 | `0.05` | 0 ~ 90 |   | `hipSpreadStep` |
| 腰射散布形状 | 枚举 | `0` |   | 枚举: `GunEdit.SpreadType` | `hipSpreadType` |
| 瞄准最小角度 | 数值 | `0.05` | 0 ~ 90 |   | `adsSpreadMin` |
| 瞄准散布最大角度 | 数值 | `0.05` | 0 ~ 90 |   | `adsSpreadMax` |
| 瞄准散布每发增加角度 | 数值 | `0` | 0 ~ 90 |   | `adsSpreadStep` |
| 瞄准散射模式 | 枚举 | `1` |   | 枚举: `GunEdit.SpreadType` | `adsSpreadType` |
| 散布恢复速度 | 数值 | `12` | 0 ~ 999 |   | `spreadResetSpeed` |
| 准星最小半径 | 数值 | `10` | 1 ~ 50 |   | `sightMin` |
| 准星最大半径 | 数值 | `40` | 1 ~ 999 |   | `sightMax` |
| 准星每发扩散大小 | 数值 | `1` | 0 ~ 50 |   | `sightStep` |
| 准星扩散速度 | 数值 | `15` | 0 ~ 100 |   | `sightDiffuseSpeed` |
| 准星恢复速度 | 数值 | `20` | 0 ~ 100 |   | `sightResetSpeed` |
| 后座力 | 数值 | `0` | -10 ~ 10 |   | `recoilBonus` |
| 垂直后座力 | 数值 | `0` | -10 ~ 10 |   | `recoilPitchBonus` |
| 水平后座力 | 数值 | `0` | -10 ~ 10 |   | `recoilYawBonus` |
| 散布 | 数值 | `0` | -10 ~ 10 |   | `spreadBonus` |
| 散布值 | 数值 | `0.4` | 0.1 ~ 1 |   | `spreadAdsBonus` |
| 散布值 | 数值 | `0.4` | 0.1 ~ 1 |   | `spreadHipBonus` |
| 换弹速度 | 数值 | `0` | -10 ~ 10 |   | `reloadTimeBonus` |
| 瞄准速度 | 数值 | `0` | -10 ~ 10 |   | `adsSwitchTimeBonus` |
| 腰射移动速度 | 数值 | `0` | -10 ~ 10 |   | `hipMoveSpeedBonus` |
| 瞄准移动速度 | 数值 | `0` | -10 ~ 10 |   | `adsMoveSpeedBonus` |
| 射程 | 数值 | `0` | -10 ~ 10 |   | `rangeBonus` |
| 枪械伤害 | 数值 | `0` | -10 ~ 10 |   | `baseDamageBonus` |
| 射速提升 | 数值 | `0` | -5 ~ 5 |   | `rpmBonus` |
| 弹道类型 | 枚举 | `0` |   | 枚举: `GunEdit.TrajectoryType` | `trajectoryType` |
| 投掷物 | 道具 | `0` |   |   | `projectileId` |
| 枪械类型 | 枚举 | `1` |   | 枚举: `GunEdit.GunType` | `gunType` |
| 伤害类型 | 枚举 | `1` |   | 枚举: `GunEdit.DamageType` | `damageType` |
| 持枪手 | 枚举 | `0` |   | 枚举: `GunEdit.GunHandSlot` | `gunHandSlot` |
| 投掷物 | 道具 | `0` |   |   | `mobProjectileId` |
| 瞄准偏移矫正X轴 | 数值 | `0` | -100 ~ 100 |   | `adsOffsetX` |
| 瞄准偏移矫正Y轴 | 数值 | `0` | -100 ~ 100 |   | `adsOffsetY` |
| 瞄准偏移矫正Z轴 | 数值 | `0` | -100 ~ 100 |   | `adsOffsetZ` |
| 移动摆动幅度 | 数值 | `0.4` | 0.01 ~ 2 |   | `fpsArmShakeAmplitude` |
| 移动摆动频率 | 数值 | `0.8` | 0.01 ~ 2 |   | `fpsArmShakeSpeed` |
| 瞄准移动摆动幅度 | 数值 | `0.2` | 0.01 ~ 2 |   | `adsArmShakeAmplitude` |
| 瞄准移动摆动速度 | 数值 | `0.4` | 0.01 ~ 2 |   | `adsArmShakeSpeed` |
| 无限弹药 | 布尔 | false |   |   | `infiniteBullet` |
| 切换枪械动画 | 模型动作 | `` |   |   | `equipAnim` |
| 腰射待机动画 | 模型动作 | `` |   |   | `fpsHipHandIdle` |
| 腰射开火动画 | 模型动作 | `` |   |   | `fpsHipHandFire` |
| 瞄准待机动画 | 模型动作 | `` |   |   | `fpsAdsHandIdle` |
| 瞄准开火动画 | 模型动作 | `` |   |   | `fpsAdsHandFire` |
| 换弹开始动画 | 模型动作 | `` |   |   | `fpsHipHandReloadPhase1` |
| 换弹动画 | 模型动作 | `` |   |   | `fpsHipHandReloadPhase2` |
| 换弹结束动画 | 模型动作 | `` |   |   | `fpsHipHandReloadPhase3` |
| 换弹开始动画 | 模型动作 | `` |   |   | `fpsHipHandReloadPhase1Empty` |
| 换弹动画 | 模型动作 | `` |   |   | `fpsHipHandReloadPhase2Empty` |
| 换弹结束动画 | 模型动作 | `` |   |   | `fpsHipHandReloadPhase3Empty` |
| 腰射上膛动画 | 模型动作 | `` |   |   | `fpsHipHandChambering` |
| 瞄准上膛动画 | 模型动作 | `` |   |   | `fpsAdsHandChambering` |
| 持枪冲刺动画 | 模型动作 | `` |   |   | `fpsHipHandRun` |
| 检视动画 | 模型动作 | `` |   |   | `fpsHipHandInspect` |
| 空仓检视动画 | 模型动作 | `` |   |   | `fpsHipHandInspectEmpty` |
| 枪械待机动画 | 模型动作 | `` |   |   | `gunIdle` |
| 枪械空挂动画 | 模型动作 | `` |   |   | `gunFireLastBullet` |
| 枪械开火动画 | 模型动作 | `` |   |   | `gunFire` |
| 换弹开始动画 | 模型动作 | `` |   |   | `gunReloadPhase1` |
| 换弹动画 | 模型动作 | `` |   |   | `gunReloadPhase2` |
| 换弹结束动画 | 模型动作 | `` |   |   | `gunReloadPhase3` |
| 换弹开始动画 | 模型动作 | `` |   |   | `gunReloadPhase1Empty` |
| 换弹动画 | 模型动作 | `` |   |   | `gunReloadPhase2Empty` |
| 换弹结束动画 | 模型动作 | `` |   |   | `gunReloadPhase3Empty` |
| 上膛动画 | 模型动作 | `` |   |   | `gunChambering` |
| 检视动画 | 模型动作 | `` |   |   | `gunInspect` |
| 空仓检视动画 | 模型动作 | `` |   |   | `gunInspectEmpty` |
| 切换枪械动画 | 模型动作 | `` |   |   | `gunEquipAnim` |
| 切换枪械空挂动画 | 模型动作 | `` |   |   | `gunEquipAnimEmpty` |
| 腰射待机动画 | 模型动作 | `` |   |   | `tpsHipHandIdle` |
| 腰射开火动画 | 模型动作 | `` |   |   | `tpsHipHandFire` |
| 换弹动画 | 模型动作 | `` |   |   | `tpsHipHandReloadPhase1` |
| 初始弹药量 | 数值 | `0` | 0 ~ 99999 |   | `defaultAmmo` |
| 冲刺移动速度 | 数值 | `1` | 0.01 ~ 100 |   | `runMoveSpeed` |
| 冲刺摆动幅度 | 数值 | `0.6` | 0.01 ~ 2 |   | `runArmShakeAmplitude` |
| 冲刺摆动频率 | 数值 | `1` | 0.01 ~ 2 |   | `runArmShakeSpeed` |
| 瞄准镜准星功能 | 布尔 | true |   |   | `adsXFunction` |
| 准星底图缩放值 | 数值 | `3` | 1 ~ 100 |   | `adsXScale` |
| 每次上弹数量 | 数值 | `1` | 1 ~ 100 |   | `reloadBulletNumEach` |
| 每次上弹数量 | 数值 | `1` | 1 ~ 100 |   | `reloadBulletNumEachEmpty` |
| 枪版本号 | 数值 | `1` |   |   | `gunVersion` |
| 瞄准视角摆动速度 | 数值 | `1` | 0.1 ~ 10 |   | `handFollowSlideSpeedAds` |
| 瞄准视角摆动幅度 | 数值 | `1` | 0.1 ~ 10 |   | `handFollowSlideRangeAds` |
| 显示枪等级文本 | 布尔 | false |   |   | `gunLevelTextShow` |
| 镜内渲染模型 | 布尔 | false |   |   | `scopeHandInside` |
| 站立移动散布倍率 | 数值 | `1.5` | 0 ~ 99999 |   | `moveSpreadBonus` |
| 站立冲刺散布倍率 | 数值 | `1` | 0 ~ 99999 |   | `runSpreadBonus` |
| 潜行待机散布倍率 | 数值 | `0.5` | -1 ~ 99999 |   | `shiftSpreadBonus` |
| 潜行移动散布倍率 | 数值 | `0.8` | 0 ~ 99999 |   | `shiftMoveSpreadBonus` |
| 跳跃散布倍率 | 数值 | `3` | 0 ~ 99999 |   | `jumpSpreadBonus` |
| 倍率恢复速度 | 数值 | `100` | 0 ~ 999 |   | `spreadBonusResetSpeed` |
| 每发增加速度 | 数值 | `15` | 0 ~ 999 |   | `spreadStepSpeed` |
| 垂直后坐力累计角度 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `recoilAngleCumulation` |
| 水平后坐力角度 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `horizontalAngle` |
| 枪口开火特效 | 特效 | `` |   |   | `particlesGunFire` |
| 子弹抛壳特效 | 特效 | `` |   |   | `particlesBulletOut` |
| 弹道特效 | 特效 | `` |   |   | `particlesBullet` |
| 子弹命中生物特效 | 特效 | `` |   |   | `particlesBulletMobHit` |
| 子弹命中地面特效 | 特效 | `` |   |   | `particlesBulletBlockHit` |
| 切换枪械音效 | 音效 | `10947` |   |   | `soundEquip` |
| 瞄准切换音效 | 音效 | `10947` |   |   | `soundSwitch` |
| 开火音效 | 音效 | `10947` |   |   | `soundFire` |
| 空枪音效 | 音效 | `10947` |   |   | `soundFireEmpty` |
| 换弹开始音效 | 音效 | `10947` |   |   | `soundReloadPhase1` |
| 换弹音效 | 音效 | `10947` |   |   | `soundReloadPhase2` |
| 换弹结束音效 | 音效 | `10947` |   |   | `soundReloadPhase3` |
| 空仓换弹开始音效 | 音效 | `10947` |   |   | `soundReloadPhase1Empty` |
| 空仓换弹音效 | 音效 | `10947` |   |   | `soundReloadPhase2Empty` |
| 空仓换弹结束音效 | 音效 | `10947` |   |   | `soundReloadPhase3Empty` |
| 上膛音效 | 音效 | `10947` |   |   | `soundChambering` |
| 技能 | 字符串 | `` |   |   | `skillId` |
| 开火镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `hipFireCameraShake` |
| 瞄准开火镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `adsFireCameraShake` |
| 换弹开始镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `reloadCameraShake1` |
| 换弹镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `reloadCameraShake2` |
| 换弹结束镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `reloadCameraShake3` |
| 换弹开始镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `reloadCameraEmptyShake1` |
| 换弹镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `reloadCameraEmptyShake2` |
| 换弹结束镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `reloadCameraEmptyShake3` |
| 上膛镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `chamberingCameraShake` |
| 切换枪械镜头晃动 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `switchWeaponCameraShake` |
| 瞄准镜准星贴图 | 图片 | `1001` |   |   | `scopeXPic` |
| 第一视角 | 分组(界面) |   |   |   | `gHoldGunTitle1` |
| 开火类型 | 枚举 | `0` |   | 枚举: `GunEdit.FireType` | `fireType` |
| 射速 | 数值 | `600` | 10 ~ 1200 |   | `rpm` |
| 弹片数 | 数值 | `1` | 1 ~ 15 |   | `bulletShrapnel` |
| 消耗数量 | 数值 | `1` | 0 ~ 99999 |   | `bulletConsume` |
| 检视 | 分组(界面) |   |   |   | `gCheck` |
| 射击模式 | 枚举 | `0` |   | 枚举: `GunEdit.AutoFireType` | `switchAutoFireType` |
| 腰射手动上膛 | 分组(界面) |   |   |   | `gHipLoad` |
| 腰射空仓换弹 | 分组(界面) |   |   |   | `gHipReloadEmpty` |
| 腰射换弹 | 分组(界面) |   |   |   | `gHipReload` |

<a id="子结构-recoilanglecumulation"></a>
#### 子结构：`recoilAngleCumulation`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 起始弹数 | 数值 | `7` | 1 ~ 99999 |   | `start` |
| 结束弹数 | 数值 | `30` | 1 ~ 99999 |   | `finish` |
| 腰射倍率 | 数值 | `1.2` | 0 ~ 10 |   | `hipTimes` |
| 缓动值 | 数值 | `0.01` | 0 ~ 90 |   | `value` |

<a id="子结构-horizontalangle"></a>
#### 子结构：`horizontalAngle`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 起始弹数 | 数值 | `7` | 1 ~ 99999 |   | `start` |
| 结束弹数 | 数值 | `30` | 1 ~ 99999 |   | `finish` |
| 缓动值 | 数值 | `-0.5` | -90 ~ 90 |   | `value` |
| 腰射倍率 | 数值 | `1` | 1 ~ 10 |   | `hipTimes` |
| 随机向右偏移 | 数值 | `0.5` | -90 ~ 90 |   | `valueEnd` |

<a id="子结构-hipfirecamerashake"></a>
#### 子结构：`hipFireCameraShake`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-adsfirecamerashake"></a>
#### 子结构：`adsFireCameraShake`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-reloadcamerashake1"></a>
#### 子结构：`reloadCameraShake1`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-reloadcamerashake2"></a>
#### 子结构：`reloadCameraShake2`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-reloadcamerashake3"></a>
#### 子结构：`reloadCameraShake3`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-reloadcameraemptyshake1"></a>
#### 子结构：`reloadCameraEmptyShake1`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-reloadcameraemptyshake2"></a>
#### 子结构：`reloadCameraEmptyShake2`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-reloadcameraemptyshake3"></a>
#### 子结构：`reloadCameraEmptyShake3`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-chamberingcamerashake"></a>
#### 子结构：`chamberingCameraShake`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="子结构-switchweaponcamerashake"></a>
#### 子结构：`switchWeaponCameraShake`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 缓动动画 | 枚举 | `linear` |   | 枚举: `GunEdit.TweenFuncName` | `tweenFun` |
| 缓动值 | 数值 | `0` | -179 ~ 180 |   | `value` |
| 时间点 | 数值 | `0` | 0 ~ 99999 |   | `time` |

<a id="枚举定义-22"></a>
### 枚举定义

**`GunHandSlot`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Right` | 0 | 右手 |
| `Left` | 1 | 左手 |

**`SpreadSet`**

| 选项 | 值 | 含义 |
|---|---|---|
| `High` | 1 | 高级 |
| `Normal` | 0 | 基础 |

**`SightMode`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Static` | 1 | 静态 |
| `Dynamic` | 0 | 动态 |

**`SightType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Sight` | 0 | 十字准星 |
| `Point` | 1 | 中心点 |

**`PointLooksType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Offical` | 0 | 官方准星 |

**`SightLooksType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Offical` | 0 | 官方准星 |

**`DamageType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Ice` | 8 | 冰冻伤害 |
| `Fire` | 4 | 燃烧伤害 |
| `Physics` | 1 | 物理伤害 |
| `Poison` | 5 | 毒素伤害 |

**`AutoFireType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Type0` | 0 | 开火时开镜 |
| `Type1` | 1 | 按下开火键开镜，松开时开火 |

**`ReloadType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `DanCang` | 1 | 盒式弹仓 |
| `DanCang2` | 2 | 筒式弹仓 |
| `DanJia` | 0 | 弹匣 |

**`TweenFuncName`**

| 选项 | 值 | 含义 |
|---|---|---|
| `quadIn` | quadIn | quadIn |
| `quadOut` | quadOut | quadOut |
| `quadInOut` | quadInOut | quadInOut |
| `cubicIn` | cubicIn | cubicIn |
| `cubicOut` | cubicOut | cubicOut |
| `cubicInOut` | cubicInOut | cubicInOut |
| `linear` | linear | linear |
| `sineIn` | sineIn | sineIn |
| `sineOut` | sineOut | sineOut |
| `sineInOut` | sineInOut | sineInOut |

**`GunType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Shotgun` | 3 | 霰弹枪 |
| `Rifle` | 4 | 步枪 |
| `Special` | 7 | 特殊武器 |
| `Machine` | 6 | 重机枪 |
| `SniperRifle` | 5 | 狙击枪 |
| `Pistol` | 1 | 手枪 |
| `Submachine` | 2 | 冲锋枪 |

**`FireType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Manual` | 2 | 手动 |
| `Auto` | 0 | 全自动 |
| `SemiAuto` | 1 | 半自动 |

**`TrajectoryType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `projectile` | 1 | 投掷物 |
| `line` | 0 | 射线 |

**`SpreadType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `NoRightDown` | 2 | 无右下 |
| `Circle` | 1 | 圆 |
| `RightUp` | 0 | 右上 |

---

<a id="枪械-1"></a>
## 枪械

> 为旧版 枪械道具添加编辑能力，可配置兼容枪械属性。

**可挂载对象**：道具　·　**组件ID**：`OldGunEdit`　·　**英文名**：Firearm

<a id="属性-44"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 射击模式 | 枚举 | `0` |   | 枚举: `OldGunEdit.FireType` | `continuousFire` |
| 初速度加成 | 数值 | `0` | 0 ~ 2 |   | `speedAdd` |
| 物理攻击 | 数值 | `30` | 0 ~ 100 |   | `attack` |
| 枪械类型 | 枚举 | `10105` |   | 枚举: `OldGunEdit.GunType` | `gunType` |
| 射击间隔 | 数值 | `300` | 10 ~ 500 |   | `fireInterval` |
| 重量 | 数值 | `0.5` | 0 ~ 20 |   | `weight` |
| 容弹量 | 数值 | `6` | 1 ~ 300 |   | `magazines` |
| 弹药 | 数值 | `15003` |   |   | `bulletID` |
| 弹药模式 | 枚举 | `1` |   | 枚举: `OldGunEdit.BulletType` | `needBullet` |

<a id="枚举定义-23"></a>
### 枚举定义

**`FireType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Manual` | 2 | 手动 |
| `Auto` | 1 | 全自动 |
| `SemiAuto` | 0 | 半自动 |

**`BulletType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Noneed` | 2 | 不需要子弹 |
| `Limited` | 1 | 有限子弹 |
| `Unlimited` | 0 | 无限子弹 |

**`GunType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `SniperRifle` | 10107 | 狙击枪 |
| `Machine` | 10108 | 重机枪 |
| `Pistol` | 10105 | 手枪 |
| `Submachine` | 10106 | 冲锋枪 |

---

<a id="食物"></a>
## 食物

> 为 食物道具添加编辑能力，可配置食用效果和恢复数值。

**可挂载对象**：道具　·　**组件ID**：`FoodEdit`　·　**英文名**：Food

<a id="属性-45"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 加饥饿耐力 | 数值 | `10` | 0 ~ 100 |   | `addFoodSat` |
| 道具面板显示 | 布尔 | false |   |   | `EffectsTips` |
| 治疗血量 | 数值 | `0` | 0 ~ 100 |   | `healAmount` |
| 获得容器 | 道具 | `0` |   |   | `container` |
| 食用触发效果 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `effects` |
| 加体力值 | 数值 | `0` | 0 ~ 100 |   | `healStamina` |
| 加饥饿度 | 数值 | `10` | 0 ~ 100 |   | `addFood` |
| 食用获得状态 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `buffs` |
| 道具面板显示 | 布尔 | false |   |   | `StatesTips` |
| 使用时间 | 数值 | `1.5` | 0.1 ~ 5 |   | `useTime` |

<a id="子结构-effects-1"></a>
#### 子结构：`effects`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 是否永久 | 布尔 | true |   |   | `isEnable` |
|   | 数值 | `0` |   |   | `id` |

<a id="子结构-buffs"></a>
#### 子结构：`buffs`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 数值 |   |   |   | `id` |
| 持续时间 | 数值 | `30` | 1 ~ |   | `time` |
| 是否永久 | 枚举 | `0` |   | 枚举: `FoodEdit.Time` | `isEnable` |

<a id="枚举定义-24"></a>
### 枚举定义

**`FoodTIngredientsType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Food` | 0 | 食材 |
| `NotFood` | 1 | 非食材 |

**`Time`**

| 选项 | 值 | 含义 |
|---|---|---|
| `NotForever` | 0 | 有限时间 |
| `Forever` | 1 | 无限时间 |

**`BarbecueType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Cooked` | 2 | 熟食 |
| `Burned` | 3 | 烧焦 |
| `No` | 0 | 不可烧烤 |
| `Raw` | 1 | 生食 |

---

<a id="使用"></a>
## 使用

> 为 道具添加使用行为编辑能力，可配置使用条件和触发效果。

**可挂载对象**：道具　·　**组件ID**：`UseEdit`　·　**英文名**：Use

<a id="属性-46"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 作用目标 | 分组(界面) |   |   |   | `targetProperty` |
| 技能ID | 数值 | `999` |   |   | `skillid` |
| 消耗类型 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `useCost` |
| 使用触发效果 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `useEffect` |
| 使用属性 | 分组(界面) |   |   |   | `useProperty` |
| 释放音效 | 音效 | `11086` |   |   | `attackSound` |
| 释放特效 | 特效 | `` |   |   | `attackEffect` |
| 特效大小 | 数值 | `1` | 0 ~ 9999999 |   | `chargeEffectSize` |
| 蓄力模式 | 枚举 | `2` |   | 枚举: `UseEdit.ChargeType` | `powerType` |
| 目标特效 | 特效 | `` |   |   | `targetEffect` |
| 蓄力时长 | 数值 | `2` | 0.1 ~ 9999999 |   | `powerTime` |
| 使用类型 | 枚举 | `1` |   | 枚举: `UseEdit.SkillType` | `useType` |
| 冷却时间 | 数值 | `5` | 0 ~ 9999999 |   | `cooldownTime` |
| 特效大小 | 数值 | `1` | 0 ~ 9999999 |   | `targetEffectSize` |
| 特效时长 | 数值 | `3` | 0 ~ 9999999 |   | `targetEffectTime` |
| 蓄力音效 | 音效 | `10198` |   |   | `chargeSound` |
| 范围长度 | 数值 | `5` | 1 ~ 320 |   | `rangeLength` |
| 使用表现 | 分组(界面) |   |   |   | `usePerformance` |
| 范围宽度 | 数值 | `5` | 1 ~ 320 |   | `rangeWidth` |
| 特效大小 | 数值 | `1` | 0 ~ 9999999 |   | `attackEffectSize` |
| 范围高度 | 数值 | `5` | 1 ~ 320 |   | `rangeHeight` |
| 蓄力表现 | 特效 | `` |   |   | `chargeEffect` |
| 使用类型 | 枚举 | `0` |   | 枚举: `UseEdit.RangeType` | `rangeType` |
| 目标队伍 | 枚举 | `0` |   | 枚举: `UseEdit.TargetTeam` | `targetTeam` |

<a id="子结构-usecost"></a>
#### 子结构：`useCost`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 消耗数值 | 数值 | `3` | 0 ~ 9999999 |   | `costNumber` |
| 消耗道具 | 道具 | `0` |   |   | `costItem` |
| 消耗类型 | 枚举 | `0` |   | 枚举: `UseEdit.CostType` | `costType` |

<a id="子结构-useeffect-1"></a>
#### 子结构：`useEffect`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 布尔 | true |   |   | `isEnable` |
|   | 数值 | `0` |   |   | `id` |

<a id="枚举定义-25"></a>
### 枚举定义

**`CostType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `third` | 2 | 道具 |
| `second` | 1 | 饥饿度 |
| `fourth` | 3 | 体力值 |
| `first` | 0 | 耐久度 |

**`TargetTeam`**

| 选项 | 值 | 含义 |
|---|---|---|
| `third` | 2 | 道具 |
| `first` | 0 | 耐久度 |
| `second` | 1 | 饥饿度 |

**`SkillType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 1 | 饥饿度 |
| `first` | 0 | 耐久度 |

**`ChargeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `third` | 2 | 道具 |
| `second` | 1 | 饥饿度 |
| `fourth` | 3 | 体力值 |
| `first` | 0 | 耐久度 |

**`RangeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 2 | 饥饿度 |
| `first` | 0 | 耐久度 |

---

<a id="手持"></a>
## 手持

> 为 道具添加手持编辑能力，可配置手持模型和动作表现。

**可挂载对象**：道具　·　**组件ID**：`HandleEdit`　·　**英文名**：Handheld Component

<a id="属性-47"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 手持获得效果 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `effects` |
| 显示到道具面板 | 布尔 | true |   |   | `isShowInTips` |

<a id="子结构-effects-2"></a>
#### 子结构：`effects`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 布尔 | true |   |   | `isEnable` |
|   | 数值 | `0` |   |   | `id` |

---

<a id="装备"></a>
## 装备

> 为 装备道具添加编辑能力，可配置装备属性和穿戴效果。

**可挂载对象**：道具　·　**组件ID**：`EquipEdit`　·　**英文名**：Equip

<a id="属性-48"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 燃烧抗性 | 数值 | `1` | 0 ~ 100 |   | `equipArmorBurn` |
| 显示到道具面板 | 布尔 | true |   |   | `EffectsTips` |
| 混乱抗性 | 数值 | `1` | 0 ~ 100 |   | `equipArmorChaos` |
| 击退抗性 | 数值 | `0` | 0 ~ 2147483647 |   | `equipRepelRes` |
| 配置文件 | 字符串 | `` |   |   | `config` |
| 装备部位 | 枚举 | `4` |   | 枚举: `EquipEdit.slotType` | `slotType` |
| 毒素抗性 | 数值 | `1` | 0 ~ 100 |   | `equipArmorToxin` |
| 版本号 | 数值 | `1` |   |   | `version` |
| 效果 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `effects` |
| 装备显示模型 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `parts` |
| 物理防御 | 数值 | `1` | 0 ~ 100 |   | `equipArmorPhysical` |
| 近战物理防御 | 数值 | `1` | 0 ~ 100 |   | `equipArmorPunch` |
| 远程物理防御 | 数值 | `1` | 0 ~ 100 |   | `equipArmorRange` |
| 爆炸防御 | 数值 | `1` | 0 ~ 100 |   | `equipArmorExplosion` |
| 元素防御 | 数值 | `1` | 0 ~ 100 |   | `equipArmorMagic` |

<a id="子结构-effects-3"></a>
#### 子结构：`effects`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 布尔 | true |   |   | `isEnable` |
|   | 数值 | `0` |   |   | `id` |

<a id="子结构-parts"></a>
#### 子结构：`parts`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 模型 | 模型 | `0` |   |   | `model` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `rotation` |
| 混乱抗性 | 数值 | `0` |   |   | `resClass` |
| 挂载部位 | 枚举 | `100` |   | 枚举: `EquipEdit.AnchorType` | `anchorPoint` |
| 混乱抗性 | 数值 | `-999` |   |   | `relevantID` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `scale` |
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `position` |
| 混乱抗性 | 数值 | `0` |   |   | `meshType` |
| 是否Avatar部件 | 枚举 | `0` |   | 枚举: `EquipEdit.PartModelType` | `modelType` |

<a id="枚举定义-26"></a>
### 枚举定义

**`slotType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Head` | 0 | 头部 |
| `Shoes` | 3 | 靴子 |
| `Custom2` | 7 | 扩展2 |
| `Custom3` | 8 | 扩展3 |
| `Custom1` | 6 | 扩展1 |
| `Leg` | 2 | 护腿 |
| `Cloak` | 4 | 背部（特殊） |
| `Breast` | 1 | 胸甲 |

**`PartModelType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Avatar` | 1 | Avatar部件 |
| `Normal` | 0 | 普通部件 |

**`AnchorType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Head` | 106 | 头部 |
| `RightHandle` | 101 | 右手 |
| `LeftFoot` | 102 | 左脚 |
| `Chest` | 105 | 胸部 |
| `LeftHandle` | 100 | 左手 |
| `Back` | 1105 | 特殊 |
| `RightFoot` | 103 | 右脚 |

---

<a id="状态效果组件"></a>
# 状态效果组件

> 定义可施加的瞬时/持续效果（伤害、爆炸、恢复、施加状态等）。（本类 8 个）

<a id="发射投掷物"></a>
## 发射投掷物

> 定义发射投掷物效果，可创建并发射投掷物。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`LaunchProjectileStatus`　·　**英文名**：Fire Projectile

<a id="属性-49"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 发射方式 | 枚举 | `0` |   | 枚举: `LaunchProjectileStatus.LaunchType` | `launchType` |
| 发射方向 | 枚举 | `0` |   | 枚举: `LaunchProjectileStatus.LaunchDir` | `launchDir` |
| 投掷物 | 道具 | `12051` |   |   | `projectile` |
| 发射方向类型 | 枚举 | `0` |   | 枚举: `LaunchProjectileStatus.LaunchDirType` | `launchDirType` |
| 初速度 | 数值 | `200` | 1 ~ 999999 |   | `initSpeed` |

<a id="枚举定义-27"></a>
### 枚举定义

**`LaunchDirType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 1 | 正后方向 |
| `first` | 0 | 正前方向 |

**`LaunchType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `first` | 0 | 正前方向 |

**`LaunchDir`**

| 选项 | 值 | 含义 |
|---|---|---|
| `third` | 2 | 正左方向 |
| `fourth` | 3 | 正右方向 |
| `first` | 0 | 正前方向 |
| `fiveth` | 4 | 正上方向 |
| `sixth` | 5 | 正下方向 |
| `second` | 1 | 正后方向 |

---

<a id="方块堆叠效果组件"></a>
## 方块堆叠效果组件

> 定义方块堆叠效果，可在堆叠变化时触发效果。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`BlockStackingStatusComp`　·　**英文名**：Block Stacking Effect Component

<a id="属性-50"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 模型展示类型 | 枚举 | `1` |   |   | `stackType` |
| 堆叠（放置）层数 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `modelCopyTypeNum` |
| 堆叠（放置）层数 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多100项 | `modelChooseTypeNum` |
| 每次取出层数 | 数值 | `1` | 1 ~ 99 |   | `takeOutNum` |
| 使用道具 | 道具 | `100` |   |   | `placeItem` |
| 是否支持取出 | 布尔 | true |   |   | `canTakeOut` |

<a id="子结构-modelcopytypenum"></a>
#### 子结构：`modelCopyTypeNum`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 方块复制个数 | 数组/列表 |   |   | 元素类型: 自定义结构; 最多100项 | `modelCopyTypeStackNum` |

<a id="子结构-modelcopytypenum-modelcopytypestacknum"></a>
##### 子结构：`modelCopyTypeNum.modelCopyTypeStackNum`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 模型 | 模型 | `` |   |   | `model` |
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `position` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `scale` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `rotation` |

<a id="子结构-modelchoosetypenum"></a>
#### 子结构：`modelChooseTypeNum`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 模型 | 模型 | `` |   |   | `ModelChooseTypeStackNum` |

---

<a id="方块食用效果组件"></a>
## 方块食用效果组件

> 定义方块食用效果，可在食用方块时触发效果。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`BlockEatStatusComp`　·　**英文名**：Block Consumption Effect Component

<a id="属性-51"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 食用方块 | 方块 | `100` |   |   | `eatBlockId` |
| 食用Tick | 数值 | `1` | 1 ~ 99 |   | `eatTick` |
| 使用道具 | 道具 | `100` |   |   | `placeItem` |
| 方块可食用 | 布尔 | false |   |   | `canEat` |

---

<a id="恢复"></a>
## 恢复

> 定义恢复效果，可恢复目标生命或相关属性。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`RecoverStatus`　·　**英文名**：Restore

<a id="属性-52"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 属性类型 | 枚举 | `0` |   | 枚举: `RecoverStatus.AttrType` | `attrType` |
| 修改类型 | 枚举 | `0` |   | 枚举: `RecoverStatus.ModifyType` | `modifyType` |
| 修改数值 | 数值 | `50` | 0 ~ 99999 |   | `modifyValue` |

<a id="枚举定义-28"></a>
### 枚举定义

**`AttrType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `third` | 2 | 设置 |
| `first` | 0 | 增加 |
| `second` | 1 | 减少 |

**`ModifyType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `third` | 2 | 设置 |
| `first` | 0 | 增加 |
| `second` | 1 | 减少 |

---

<a id="施加状态"></a>
## 施加状态

> 定义施加状态效果，可给目标添加指定状态。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`ApplyBuffStatus`　·　**英文名**：Apply Status Effect

<a id="属性-53"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 持续时间 | 数值 | `3` | 0 ~ 99999 |   | `duration` |
| 是否永久 | 布尔 | false |   |   | `isPermanent` |
| 状态 | 状态(Buff) | `3001` |   |   | `status` |

---

<a id="通用方块放置组件"></a>
## 通用方块放置组件

> 定义通用方块放置效果，可按参数放置或替换方块。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`CommonBlockPlace`　·　**英文名**：Generic Block Placement Component

<a id="属性-54"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 放置消耗 | 数值 | `1` | 1 ~ 99 |   | `placeCost` |
| 可放置此方块上 | 方块 | `100` |   |   | `canPlaceOnBlock` |
| 放置方块 | 方块 | `100` |   |   | `placeBlock` |
| 放置类型 | 枚举 | `1` |   | 枚举: `CommonBlockPlace.PlaceTypeGroup` | `placeType` |

<a id="枚举定义-29"></a>
### 枚举定义

**`PlaceTypeGroup`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Farmland` | 1 | 耕地作物 |
| `Pit` | 2 | 土坑作物 |
| `RiceField` | 3 | 水田作物 |
| `NoBlock` | 6 | 无需种植方块作物 |
| `CustomBlock` | 5 | 自定义方块作物 |
| `TrellisFeld` | 4 | 藤蔓作物 |

---

<a id="引发爆炸"></a>
## 引发爆炸

> 定义爆炸效果，可在目标位置触发爆炸。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`DoExplodeStatus`　·　**英文名**：Trigger Explosion

<a id="属性-55"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 是否破坏方块 | 枚举 | `0` |   | 枚举: `DoExplodeStatus.DestroyBlock` | `destroyBlock` |
| 伤害类型 | 枚举 | `0` |   | 枚举: `DoExplodeStatus.HarmType` | `harmType` |
| 伤害点数 | 数值 | `5` | 0 ~ 9999999 |   | `harmValue` |
| 爆炸范围 | 数值 | `5` | 0 ~ 99999 |   | `explodeRange` |
| 爆炸范围类型 | 枚举 | `0` |   | 枚举: `DoExplodeStatus.ExplodeRangeType` | `explodeRangeType` |

<a id="枚举定义-30"></a>
### 枚举定义

**`DestroyBlock`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 1 | 否 |
| `first` | 0 | 是 |

**`HarmType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `first` | 0 | 是 |

**`ExplodeRangeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 1 | 否 |
| `first` | 0 | 是 |

---

<a id="造成伤害"></a>
## 造成伤害

> 定义伤害效果，可对目标造成指定伤害。

**可挂载对象**：瞬时状态效果　·　**组件ID**：`DoHarmStatus`　·　**英文名**：Deal Damage

<a id="属性-56"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 伤害类型 | 枚举 | `0` |   | 枚举: `DoHarmStatus.HarmType` | `harmType` |
| 基础伤害 | 数值 | `10` | 0 ~ 999999 |   | `baseHarmValue` |
| 攻击类型 | 枚举 | `0` |   | 枚举: `DoHarmStatus.AttackType` | `attackType` |

<a id="枚举定义-31"></a>
### 枚举定义

**`HarmInherit`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 1 | 自动 |
| `first` | 0 | 不继承 |

**`HarmType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `third` | 4 | 燃烧 |
| `fourth` | 5 | 毒素 |
| `first` | 0 | 不继承 |
| `fiveth` | 6 | 混乱 |
| `seventh` | 8 | 冰冻 |
| `sixth` | 7 | 闪电 |
| `second` | 1 | 自动 |

**`AttackType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `second` | 1 | 自动 |
| `first` | 0 | 不继承 |

---

<a id="通用-对象组件"></a>
# 通用/对象组件

> 可挂载在多种对象上的通用能力（模型、变换、特效、音效、物理、区域等）。（本类 9 个）

<a id="变换"></a>
## 变换

> 为对象添加变换能力，可配置和读写位置、旋转、缩放等空间信息。

**可挂载对象**：实体、生物、玩家　·　**组件ID**：`Transform`　·　**英文名**：transform

<a id="属性-57"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `position` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `scale` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `rotation` |

<a id="方法-接口-5"></a>
### 方法 / 接口

- `SetWorldRotationEuler(`Mini.Rotation`)` — 设置世界旋转：设置对象的世界欧拉角旋转。
  - 参数1 `Mini.Rotation`：世界旋转欧拉角。
- `GetPosition()` — 获取局部坐标：获取对象的局部坐标。
  - 返回 三维向量：返回对象相对父节点的局部坐标。
- `SetScale(`Mini.Scale`)` — 设置局部缩放：设置对象的局部缩放。
  - 参数1 `Mini.Scale`：局部缩放。
- `GetScale()` — 获取局部缩放：获取对象的局部缩放。
  - 返回 `Mini.Scale`：返回对象相对父节点的局部缩放。
- `GetRotationEuler()` — 获取局部旋转：获取对象的局部欧拉角旋转。
  - 返回 `Mini.Rotation`：返回对象相对父节点的局部旋转欧拉角。
- `SetRotationEuler(`Mini.Rotation`)` — 设置局部旋转：设置对象的局部欧拉角旋转。
  - 参数1 `Mini.Rotation`：局部旋转欧拉角。
- `SetPosition(三维向量)` — 设置局部坐标：设置对象的局部坐标。
  - 参数1 三维向量：局部坐标。
- `GetWorldRotationEuler()` — 获取世界旋转：获取对象的世界欧拉角旋转。
  - 返回 `Mini.Rotation`：返回对象在世界空间中的旋转欧拉角。
- `GetWorldPosition()` — 获取世界坐标：获取对象的世界坐标。
  - 返回 三维向量：返回对象在世界空间中的坐标。
- `SetWorldPosition(三维向量)` — 设置世界坐标：设置对象的世界坐标。
  - 参数1 三维向量：世界坐标。
- `SetWorldScale(`Mini.Scale`)` — 设置世界缩放：设置对象的世界缩放。
  - 参数1 `Mini.Scale`：世界缩放。
- `GetWorldScale()` — 获取世界缩放：获取对象的世界缩放。
  - 返回 `Mini.Scale`：返回对象在世界空间中的缩放。

---

<a id="反弹组件"></a>
## 反弹组件

> 为对象添加反弹能力，可配置碰撞后的反弹表现。

**可挂载对象**：实体　·　**组件ID**：`Rebound`　·　**英文名**：Rebound

<a id="属性-58"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 弹力 | 数值 | `100` | 0 ~ 500 |   | `speed` |

---

<a id="模型"></a>
## 模型

> 为对象添加模型能力，可配置模型、材质、动画等。

**可挂载对象**：实体、生物、玩家、方块、道具　·　**组件ID**：`Model`　·　**英文名**：Model

<a id="属性-59"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 模型 | 模型 | `` |   |   | `model` |
| 资源包资源文件类型(obj/fbx/cm) | 数值 | `0` |   |   | `block_restype` |
| 模型是否静态 | 数值 | `0` |   |   | `block_isStatic` |
| 部件组 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多20项 | `anchorMeshGroup` |
| 是否使用自定义模型 | 布尔 | true |   |   | `useCustomModel` |
| 材质组 | 数组/列表 | `{}` |   | 元素类型: 自定义结构 | `materialGroup` |
| 是否显示 | 布尔 | true |   |   | `visibility` |

> **内部字段（1，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `materialCount` | 数值 | `0` |

<a id="子结构-anchormeshgroup"></a>
#### 子结构：`anchorMeshGroup`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| Avatar绑定点 | 枚举 | `1` |   | 枚举: `Model.AvatarAnchorType` | `avatarAnchorPoint` |
| 模型 | 模型 |   |   |   | `model` |
| 旋转 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `rotation` |
| 部件标识 | 字符串 | `` |   |   | `partName` |
| 位置 | 三维向量 | `{"z":0,"x":0,"y":0}` | (向量范围) |   | `position` |
| 是否Avatar部件 | 枚举 | `0` |   | 枚举: `Model.PartType` | `partType` |
| 骨骼挂点 | 骨骼挂点 |   |   |   | `boneName` |
| 缩放 | 三维向量 | `{"z":1,"x":1,"y":1}` | (向量范围) |   | `scale` |
| 枪骨骼绑定点 | 枚举 | `1014` |   | 枚举: `Model.GunAnchorType` | `gunAnchorPoint` |

> **内部字段（1，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `materialGroup` | 数组/列表 |   |

<a id="子结构-materialgroup"></a>
#### 子结构：`materialGroup`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 材质 | `Mini.Material` | `mat_79000203` |   |   | `material` |
| 透明度 | 数值 | `1` | 0 ~ 1 |   | `alpha` |
| 纯色 | 布尔 | false |   |   | `pureColor` |
| 颜色 | 颜色 | `{"r":255,"g":255,"b":255,"a":255}` |   |   | `color` |
| 材质 | `Mini.Material` | `` |   |   | `matTemplate` |

<a id="枚举定义-32"></a>
### 枚举定义

**`GunAnchorType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Sight1` | 1006 | 瞄准镜1 |
| `Sight2` | 1007 | 瞄准镜2 |
| `FrontSight` | 1013 | 准星 |
| `FishBone` | 1008 | 鱼骨 |
| `Laser` | 1002 | 镭射 |
| `UpperRail` | 1009 | 上导轨 |
| `Muzzle` | 1001 | 枪口 |
| `LowerRail` | 1010 | 下导轨 |
| `RearSight` | 1014 | 照门 |
| `LeftRail` | 1011 | 左导轨 |
| `RightRail` | 1012 | 右导轨 |
| `Grip` | 1004 | 握把 |
| `Clip` | 1003 | 弹夹 |
| `Butt` | 1005 | 枪托 |

**`AvatarAnchorType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Head` | 1 | 头饰 |
| `Shoe` | 7 | 鞋子 |
| `Jacket` | 4 | 上衣 |
| `FootPrint` | 9 | 脚印 |
| `Back_Ornament` | 8 | 背饰 |
| `Skin` | 10 | 肤色 |
| `Face_Ornament` | 3 | 面饰 |
| `Face` | 2 | 表情 |
| `Body` | 0 | 装饰 |
| `Hand_Ornament` | 5 | 手饰 |
| `Trousers` | 6 | 裤子 |

**`PartType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Avatar` | 1 | Avatar部件 |
| `Normal` | 0 | 普通部件 |

<a id="方法-接口-6"></a>
### 方法 / 接口

- `PlayAni(模型动作, 数值, 布尔)` — 播放动画：播放对象模型动画。
  - 参数1 模型动作：动画名称或编号。
  - 参数2 数值：播放速度。
  - 参数3 布尔：是否循环播放。
- `AddAnchorMeshItemForTrigger(模型, 骨骼挂点, 三维向量, `Mini.Scale`, `Mini.Rotation`, 字符串)` — 新增子部件：在指定骨骼挂点新增模型子部件。
  - 参数1 模型：子部件模型。
  - 参数2 骨骼挂点：骨骼挂点，挂点无效时使用默认部位。
  - 参数3 三维向量：相对位置。
  - 参数4 `Mini.Scale`：缩放。
  - 参数5 `Mini.Rotation`：旋转。
  - 参数6 字符串：部件名。
- `SetAlpha(数值, 数值)` — 设置材质透明度：设置对象的材质透明度。
  - 参数1 数值：第n个材质
  - 参数2 数值：透明度：n
- `GetAlpha(数值)` — 获取材质透明度：获取指定材质的透明度。
  - 参数1 数值：第n个材质。
  - 返回 数值：返回透明度数值；未获取到模型组件时返回 1.0。
- `SetModel(模型)` — 设置模型：设置对象的模型资源。
  - 参数1 模型：模型资源。
- `GetModel()` — 获取模型：获取对象的模型。
  - 返回 模型：返回对象的模型。
- `GetColor(数值)` — 获取颜色：获取指定材质的颜色。
  - 参数1 数值：第n个材质。
  - 返回 颜色：返回指定材质的颜色值，未获取到模型组件时可能返回 nil。
- `RemoveAnchorMeshItemByName(字符串)` — 删除子部件（部件名）：按部件名删除子部件。
  - 参数1 字符串：部件名。
- `SetAnchorMeshItemAttribute(数值, 模型, 骨骼挂点, 三维向量, `Mini.Scale`, `Mini.Rotation`, 字符串)` — 修改子部件：修改指定子部件的模型、挂点和变换属性。
  - 参数1 数值：子部件编号；大于 0 修改指定子部件，否则遍历全部。
  - 参数2 模型：子部件模型。
  - 参数3 骨骼挂点：骨骼挂点，挂点无效时不设置挂点。
  - 参数4 三维向量：相对位置。
  - 参数5 `Mini.Scale`：缩放。
  - 参数6 `Mini.Rotation`：旋转。
  - 参数7 字符串：部件名。
- `RemoveAnchorMeshItem(数值)` — 删除子部件（编号）：按编号删除子部件；编号小于等于 0 时删除全部子部件。
  - 参数1 数值：子部件编号；小于等于 0 表示删除全部。
- `SetSubModelVisible(字符串, 布尔)` — 设置子模型可见性：设置指定子模型是否可见。
  - 参数1 字符串：子模型名。
  - 参数2 布尔：是否可见。
- `SetColor(数值, 颜色)` — 设置颜色：设置指定材质的颜色。
  - 参数1 数值：第n个材质。
  - 参数2 颜色：颜色值。
- `RemoveAnchorMeshItemByBoneName(骨骼挂点)` — 删除子部件（骨骼）：按骨骼挂点删除子部件。
  - 参数1 骨骼挂点：骨骼挂点名称。

---

<a id="区域"></a>
## 区域

> 为对象添加区域能力，可配置区域大小并用于范围检测或触发。

**可挂载对象**：实体　·　**组件ID**：`Area`　·　**英文名**：Area

<a id="属性-60"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 大小 | 三维向量 | `{"z":1,"x":1,"y":1}` |   |   | `boxSize` |

> **内部字段（1，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `areaUuid` | 数值 | `0` |

---

<a id="特效"></a>
## 特效

> 为对象添加特效能力，可配置特效资源并控制播放、循环和停止。

**可挂载对象**：实体、区域、位置、投掷物对象、掉落物　·　**组件ID**：`Effect`　·　**英文名**：Special effect

<a id="属性-61"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 循环 | 布尔 | true |   |   | `isLoop` |
| 特效 | 特效 | `0` |   |   | `particleId` |

<a id="方法-接口-7"></a>
### 方法 / 接口

- `PlayParticle(特效, 布尔, 数值, 布尔)` — 设置特效并播放：设置对象特效并立即播放。
  - 参数1 特效：特效资源。
  - 参数2 布尔：是否强制播放，不填默认 false。
  - 参数3 数值：Y轴偏移，单位为格，不填默认 0。
  - 参数4 布尔：是否循环播放，不填默认 false。

---

<a id="位置"></a>
## 位置

> 为对象添加位置标记能力，用于记录和访问对象位置相关数据。

**可挂载对象**：实体　·　**组件ID**：`Position`　·　**英文名**：Location

<a id="属性-62"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|

> **内部字段（1，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `posUuid` | 数值 | `0` |

---

<a id="物理"></a>
## 物理

> 为对象添加物理碰撞能力，可配置物理类型、碰撞体形状与尺寸、物理材质、质量、阻尼、重力及碰撞/触发事件。

**可挂载对象**：实体　·　**组件ID**：`Physics`　·　**英文名**：physics

<a id="属性-63"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 静摩擦力 | 数值 | `0.5` | 0 ~ 1 |   | `staticFriction` |
| 动摩擦力 | 数值 | `0.5` | 0 ~ 1 |   | `dynamicFriction` |
| 弹力 | 数值 | `0.5` | 0 ~ 1 |   | `restitution` |
| 质量 | 数值 | `60` | 0.1 ~ 100000 |   | `mass` |
| 阻力 | 数值 | `0.5` | 0 ~ 1 |   | `drag` |
| 角阻力 | 数值 | `0.5` | 0 ~ 1 |   | `angularDrag` |
| 启用重力 | 布尔 | true |   |   | `isUseGravity` |
| 碰撞事件 | 布尔 | false |   |   | `isOpenEvent` |
| 碰撞盒 | 枚举 | `1` |   | 枚举: `Physics.ColliderShape` | `colliderShape` |
| 高度 | 数值 | `1` |   |   | `height` |
| 减面 | 布尔 | false |   |   | `isConvex` |
| 碰撞盒 | 分组(界面) |   |   |   | `colliderShapeEnter` |
| 物理材质 | 分组(界面) |   |   |   | `phyMaterialEnter` |
| 碰撞消息 | 自定义消息 | `` |   |   | `collideMsg` |
| 进入消息 | 自定义消息 | `` |   |   | `enterMsg` |
| 半径 | 数值 | `1` |   |   | `capsuleRadius` |
| 半径 | 数值 | `0.5` |   |   | `sphereRadius` |
| 离开消息 | 自定义消息 | `` |   |   | `leaveMsg` |
| 碰撞盒大小 | 三维向量 | `{"z":1,"x":1,"y":1}` |   |   | `boxSize` |
| 中心位置 | 三维向量 | `{"z":0,"x":0,"y":0.5}` |   |   | `boxCenter` |
| 中心位置 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `capsuleCenter` |
| 中心位置 | 三维向量 | `{"z":0,"x":0,"y":0}` |   |   | `sphereCenter` |
| 物理类型 | 枚举 | `2` |   | 枚举: `Physics.PhysicsType` | `physicsType` |

> **内部字段（1，一般无需配置）**
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | `isKinematic` | 布尔 | false |

<a id="枚举定义-33"></a>
### 枚举定义

**`PhysicsType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Static` | 2 | 静态物 |
| `Dynamic` | 1 | 可动物体 |
| `Trigger` | 3 | 区域 |
| `None` | 0 | 无物理效果 |

**`ColliderShape`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Sphere` | 0 | 球体 |
| `Box` | 1 | 立方体 |
| `Capsule` | 2 | 胶囊体 |
| `Mesh` | 3 | 跟随模型 |

---

<a id="音效"></a>
## 音效

> 为对象添加声音能力，可配置音效资源、播放方式和播放控制。

**可挂载对象**：实体、区域、位置、投掷物对象、掉落物　·　**组件ID**：`Sound`　·　**英文名**：Sound Effect

<a id="属性-64"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 立即开始 | 布尔 | true |   |   | `isPlayNow` |
| 音量 | 数值 | `0.5` | 0 ~ 1 |   | `volume` |
| 循环 | 布尔 | true |   |   | `isLoop` |
| 播放方式 | 枚举 | `1` |   | 枚举: `Sound.playModeType` | `playingMode` |
| 音效源 | 音效 | `0` |   |   | `soundId` |
| 播放预览 | 分组(界面) |   |   |   | `playblast` |

<a id="枚举定义-34"></a>
### 枚举定义

**`startType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `AfterStart` | 3 | 3 |
| `None` | 0 | 0 |
| `OnStart` | 1 | 1 |
| `OnPreview` | 2 | 2 |

**`playModeType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `ThreeD` | 1 | 3D |
| `TwoD` | 2 | 2D |

<a id="方法-接口-8"></a>
### 方法 / 接口

- `PlaySound()` — 播放声音：按当前声音配置播放音效。

---

<a id="运动器组件"></a>
## 运动器组件

> 为对象添加单个运动器能力，可配置运动时间、循环、起止位置和触发方式。

**可挂载对象**：实体　·　**组件ID**：`ActionGroup`　·　**英文名**：Motion Device

<a id="属性-65"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 中心点 | 分组(界面) |   |   |   | `jump_jump2` |
| 中心点 | 三维向量 | `{"z":0,"x":0,"y":0.5}` | (向量范围) |   | `center` |
| 运动器 | 数组/列表 | 见下方说明 |   | 元素类型: `Mini.Action`; 最多20项 | `actionArray` |

---

<a id="编辑类组件"></a>
# 编辑类组件

> 用于资源编辑的组件（界面、状态、配方、熔炼、地形等）。（本类 5 个）

<a id="标签"></a>
## 标签

> 为对象添加标签能力，可添加、删除、查询和同步标签。

**可挂载对象**：实体、生物、玩家、方块、道具、状态、配方编辑、熔炼编辑　·　**组件ID**：`Tag`　·　**英文名**：Tag

<a id="属性-66"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 标签组 | 数组/列表 | `{}` |   | 元素类型: `Mini.Tag` | `tags` |

<a id="方法-接口-9"></a>
### 方法 / 接口

- `AddTag(`Mini.Tag`, 数值)` — 添加标签：为对象添加标签。
  - 参数1 `Mini.Tag`：要添加的标签。
  - 参数2 数值：标签数量或匹配模式参数。
  - 返回 布尔：返回是否成功添加标签，方块对象或标签组件不可用时返回 false。
- `GetTag()` — 获取标签：获取对象当前拥有的标签列表。
  - 返回 数组/列表：返回标签数组；方块编辑对象或标签组件不可用时可能返回 nil。
- `DeleteTag(`Mini.Tag`, 数值)` — 删除标签：删除对象上的标签。
  - 参数1 `Mini.Tag`：要删除的标签。
  - 参数2 数值：标签数量或匹配模式参数。
  - 返回 布尔：返回是否成功删除标签，方块对象或标签组件不可用时返回 false。
- `ClearTag()` — 清空标签：清空对象上的所有标签。
  - 返回 布尔：返回是否成功清空标签，方块对象或标签组件不可用时返回 false。
- `HasTag(`Mini.Tag`, 数值, 布尔)` — 查找标签：检查对象是否拥有指定标签。
  - 参数1 `Mini.Tag`：要查找的标签。
  - 参数2 数值：匹配方式。
  - 参数3 布尔：是否精确匹配。
  - 返回 布尔：返回是否匹配到标签，参数无效、方块对象或标签组件不可用时返回 false。

---

<a id="配方"></a>
## 配方

> 为 添加合成配方编辑能力，可配置合成材料和产物。

**可挂载对象**：配方编辑　·　**组件ID**：`CraftingEdit`　·　**英文名**：Recipes

<a id="属性-67"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 最低所需制作工具 | 枚举 | 见下方说明 |   | 枚举: `CraftingEdit.RequirementToolsEnum` | `lowestRequirementTools` |
| copyid | 数值 | `1` |   |   | `copyid` |
| 需要的材料 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多6项 | `requirementMaterial` |
| 配方类型 | 枚举 | `0` |   | 枚举: `CraftingEdit.TypeEnum` | `type` |
| 目标产物 | 道具 | `0` |   |   | `product` |
| 生产数量 | 数值 | `1` | 1 ~ 64 |   | `produceCount` |
| 配方子类型 | 枚举 | `2` |   | 枚举: `CraftingEdit.SubTypeEnum` | `subType` |

<a id="子结构-requirementmaterial"></a>
#### 子结构：`requirementMaterial`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|

<a id="枚举定义-35"></a>
### 枚举定义

**`SubTypeEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `subType21515` | 21515 | Shields |
| `subType21559` | 21559 | Fortification |
| `subType21516` | 21516 | Back Gear |
| `subType21560` | 21560 | Special Items |
| `subType21517` | 21517 | Bows |
| `subType21561` | 21561 | Armory |
| `subType21518` | 21518 | Staffs |
| `subType21562` | 21562 | Juice |
| `subType21519` | 21519 | Recovery Items |
| `subType21563` | 21563 | Food |
| `subType21520` | 21520 | Production Tools |
| `subType21564` | 21564 | Armory |
| `subType21521` | 21521 | Farming & Breeding Devices |
| `subType21522` | 21522 | Lighting Tools |
| `subType21523` | 21523 | Musical Instruments |
| `subType21524` | 21524 | Sports Goods |
| `subType21525` | 21525 | Pigments |
| `subType21526` | 21526 | Oxygen Supply Devices |
| `subType21527` | 21527 | Basic Materials |
| `subType21528` | 21528 | Mineral Materials |
| `subType21529` | 21529 | Seeds |
| `subType21530` | 21530 | Special Materials |
| `subType21531` | 21531 | Storage Chests |
| `subType21532` | 21532 | Beds |
| `subType21533` | 21533 | Doors |
| `subType21534` | 21534 | Fences |
| `subType21535` | 21535 | Windows |
| `subType21536` | 21536 | Wall Decorations |
| `subType256` | 256 | Chair |
| `subType21537` | 21537 | Stone Bricks |
| `subType257` | 257 | Table |
| `subType686` | 686 | Upright Lamina |
| `subType709` | 709 | Cantboard |
| `subType731` | 731 | Cantboard (Thin) |
| `subType753` | 753 | Cantboard (Vertical/Thin) |
| `subType21542` | 21542 | Mechanical Devices |
| `subType21543` | 21543 | Star Energy Devices |
| `subType888` | 888 | Triangular Column |
| `subType21540` | 21540 | Creative Hammer |
| `subType21547` | 21547 | Branches |
| `subType21544` | 21544 | Decoration Blocks |
| `subType21500` | 21500 |   |
| `subType21556` | 21556 | Fishing Rods |
| `subType21545` | 21545 | Signs |
| `subType21552` | 21552 | Special Weapons |
| `subType21538` | 21538 | Totems |
| `subType21546` | 21546 | Music Devices |
| `subType2` | 2 | Wooden Board |
| `subType942` | 942 | Archboard (Thin) |
| `subType996` | 996 | Pyramid |
| `subType21558` | 21558 | Custom |
| `subType21554` | 21554 | Wardrobes |
| `subType21548` | 21548 | Terrain Decorations |
| `subType775` | 775 | Riser |
| `subType21501` | 21501 |   |
| `subType21549` | 21549 | Vehicles |
| `subType21502` | 21502 |   |
| `subType21541` | 21541 | Glass |
| `subType21503` | 21503 |   |
| `subType969` | 969 | Archboard (Vertical/Thin) |
| `subType21504` | 21504 |   |
| `subType128` | 128 | Lamina |
| `subType21505` | 21505 |   |
| `subType21506` | 21506 |   |
| `subType134` | 134 | Stair |
| `subType21539` | 21539 | Banners |
| `subType21507` | 21507 |   |
| `subType21553` | 21553 | Flower Pots |
| `subType21508` | 21508 |   |
| `subType21550` | 21550 | Special Tools |
| `subType21509` | 21509 |   |
| `subType915` | 915 | Archboard |
| `subType21510` | 21510 |   |
| `subType21555` | 21555 | Iron Ingots |
| `subType21511` | 21511 |   |
| `subType21551` | 21551 | Thrown Items |
| `subType21512` | 21512 |   |
| `subType14` | 14 | Smelting Table |
| `subType21513` | 21513 |   |
| `subType21557` | 21557 | Display Stands |
| `subType21514` | 21514 |   |

**`RequirementToolsEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `silverPot` | 795 | Mithril Pan |
| `stonePot` | 794 | Stone Pot |
| `emptyHand` | 11000 | Empty-handed |
| `completeWorker` | 797 | Crafting Table |

**`TypeEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `base` | 0 | 基础 |
| `equipment` | 1 | 装备 |
| `material` | 3 | 材料 |
| `machine` | 6 | 机械 |
| `tool` | 2 | 道具 |
| `building` | 4 | 建筑 |

---

<a id="熔炼"></a>
## 熔炼

> 为 添加熔炉配方编辑能力，可配置烧炼材料和结果。

**可挂载对象**：熔炼编辑　·　**组件ID**：`FurnaceEdit`　·　**英文名**：Smelting

<a id="属性-68"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| copyid | 数值 | `1` |   |   | `copyid` |
| 是否作为燃料 | 布尔 | true |   |   | `CanBurn` |
| 每秒燃烧温度 | 数值 | `120` | 5 ~ 500 |   | `ProvideHeat` |
| 燃烧时间 | 数值 | `20` | 5 ~ 2000 |   | `Heat` |
| 类型 | 枚举 | `0` |   | 枚举: `FurnaceEdit.FurnaceType` | `Type` |
| 熔炼产出 | 道具 | `` |   |   | `Result` |
| 熔炼原料 | 道具 | `` |   |   | `MaterialID` |
| 原料熔炼时间 | 数值 | `80` | 5 ~ 2000 |   | `BurnTime` |

<a id="枚举定义-36"></a>
### 枚举定义

**`FurnaceType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Bonfire` | 2 | 篝火 |
| `Furnace` | 0 | 冶炼 |

---

<a id="页面设置"></a>
## 页面设置

> 为项目添加 UI 工程配置能力，用于设置场景 UI 资源。

**可挂载对象**：UI编辑界面　·　**组件ID**：`UIProjectSet`　·　**英文名**：Page settings

<a id="属性-69"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| 背景颜色 | 枚举 | `1` |   | 枚举: `UIProjectSet.bgColorEnum` | `bgColor` |
| 新页面打开时关闭 | 布尔 | false |   |   | `openOtherCloseMe` |
| 层级 | 数值 | `1` |   |   | `level` |
| 半透遮罩 | 布尔 | false |   |   | `frameMask` |
| 点击遮罩关闭界面 | 布尔 | true |   |   | `clickFrameMask` |
| 相对系统层级 | 枚举 | `0` |   | 枚举: `UIProjectSet.systemLevelEnum` | `systemLevel` |
| 进入游戏打开界面 | 布尔 | true |   |   | `enterGameShow` |
| 触发时呼出鼠标 | 布尔 | false |   |   | `openShowMouse` |

<a id="枚举定义-37"></a>
### 枚举定义

**`systemLevelEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `lowByMiniMapFrame` | 1 | 小地图下 |
| `highByMiniMapFrame` | 2 | 小地图上 |
| `lowByBackPackFrame` | 3 | 背包下 |
| `highByBackPackFrame` | 4 | 背包上 |
| `none` | 0 | 自定义层级 |

**`bgColorEnum`**

| 选项 | 值 | 含义 |
|---|---|---|
| `white` | 3 | 白色 |
| `lightGray` | 1 | 浅灰色 |
| `darkGrey` | 2 | 深灰色 |

---

<a id="状态-1"></a>
## 状态

> 为 状态添加编辑能力，可配置状态效果、持续时间和触发规则。

**可挂载对象**：状态　·　**组件ID**：`StatusEdit`　·　**英文名**：Status

<a id="属性-70"></a>
### 属性

| 属性名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
| copyid | 状态(Buff) | `1001000` |   |   | `copyid` |
| 名字 | 字符串 | `` |   |   | `name` |
| 状态类型 | 枚举 | `0` |   | 枚举: `StatusEdit.type` | `type` |
| 特效 | 特效 | `` |   |   | `particlesId` |
| 死亡不清除 | 布尔 | true |   |   | `statusDeathClear` |
| 优先级 | 枚举 | `1` |   | 枚举: `StatusEdit.priority` | `priority` |
| 受到伤害清除状态 | 布尔 | true |   |   | `statusDamageClear` |
| 音效源 | 音效 | `10947` |   |   | `soundId` |
| 主动攻击清除状态 | 布尔 | true |   |   | `statusAttackClear` |
| 在状态栏隐藏 | 布尔 | false |   |   | `hide` |
| 描述： | 字符串 | `` |   |   | `desc` |
| 效果 | 数组/列表 | `{}` |   | 元素类型: 自定义结构; 最多10项 | `effects` |
| 图标 | 图片 | `1001` |   |   | `iconId` |
| 触发类型 | 枚举 | `0` |   | 枚举: `StatusEdit.triggerTimeEnumType` | `triggerTimeType` |
| 时长 | 数值 | `10` | 1 ~ 1200 |   | `limitTime` |

<a id="子结构-effects-4"></a>
#### 子结构：`effects`

| 字段名 | 类型 | 默认值 | 取值范围 | 说明 | 字段 |
|---|---|---|---|---|---|
|   | 布尔 | true |   |   | `isEnable` |
|   | 数值 | `0` |   |   | `id` |

<a id="枚举定义-38"></a>
### 枚举定义

**`priority`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Cover` | 1 | 覆盖 |
| `NoCover` | 2 | 并存 |

**`triggerTimeEnumType`**

| 选项 | 值 | 含义 |
|---|---|---|
| `NoLimit` | 1 | 永久触发 |
| `Limit` | 0 | 持续触发 |

**`type`**

| 选项 | 值 | 含义 |
|---|---|---|
| `Disadvantage` | 1 | 有害状态 |
| `Advantage` | 0 | 有益状态 |

---

<a id="附录-脚本组件-api-常见陷阱"></a>
# 附录：脚本组件 API 常见陷阱

> 自定义脚本组件（非上表 71 个官方组件）编写时，AI 与开发者应优先查阅 [componentapi](../introduction/componentapi.md)。以下为高频踩坑。

<a id="doperiodictask-第-4-参-count"></a>
## `DoPeriodicTask` 第 4 参 `count`

```lua
self:DoPeriodicTask(fn, interval)           -- ✅ 无限次（推荐）
self:DoPeriodicTask(fn, interval, 0, 10)    -- ✅ 共执行 10 次
self:DoPeriodicTask(fn, interval, 0, -1)    -- ❌ 不会无限；-1 导致任务直接停止
```

| 场景 | 正确写法 |
|---|---|
| 无限循环 | 只传 `fn` + `interval`，**省略**第 3、4 参 |
| 有限次数 | 第 4 参传 **正整数**（≥1） |
| 想表示「无限」 | **不要**传 `-1`；引擎不支持用负数表示无限 |

完整 API 说明见 [componentapi — DoPeriodicTask](../introduction/componentapi.md#doperiodictask)。

---
