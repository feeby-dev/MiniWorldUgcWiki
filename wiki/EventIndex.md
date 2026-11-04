# 迷你世界 UGC3.0 事件索引

| 事件类型 | 页面 | 事件数 | 注册方式 |
|---|---|---|---|
| 组件事件管理 | [pages/apis/componentevent.md](pages/apis/componentevent.md) | 71 | `self:AddEvent(ObjectEvent.Xxx, fn)`，挂在对象上的组件事件 |
| 触发器事件管理 | [pages/apis/triggerevent.md](pages/apis/triggerevent.md) | 172 | `self:AddTriggerEvent(TriggerEvent.Xxx, fn)`，全局触发器事件 |

事件参数为 nil 时，可改用 `CurEventParam` 获取，字段说明见 [触发器事件管理](pages/apis/triggerevent.md)。

## 组件事件管理

### 玩家

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`ObjectEvent.PlayerEnterGame`](pages/apis/componentevent.md#objectevent-playerentergame) | 当 此玩家 进入游戏 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerLeaveGame`](pages/apis/componentevent.md#objectevent-playerleavegame) | 当 此玩家 离开游戏 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`ObjectEvent.PlayerVictory`](pages/apis/componentevent.md#objectevent-playervictory) | 当 此玩家 游戏胜利 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerDefeat`](pages/apis/componentevent.md#objectevent-playerdefeat) | 当 此玩家 游戏失败 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerClickBlock`](pages/apis/componentevent.md#objectevent-playerclickblock) | 当 此玩家 点击任意方块 | blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
| [`ObjectEvent.PlayerClickPlayer`](pages/apis/componentevent.md#objectevent-playerclickplayer) | 当 此玩家 点击任意玩家 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerClickMob`](pages/apis/componentevent.md#objectevent-playerclickmob) | 当 此玩家 点击任意生物 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerClickProjectile`](pages/apis/componentevent.md#objectevent-playerclickprojectile) | 当 此玩家 点击任意投掷物 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerClickDropItem`](pages/apis/componentevent.md#objectevent-playerclickdropitem) | 当 此玩家 点击任意掉落物 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerClickEntity`](pages/apis/componentevent.md#objectevent-playerclickentity) | 当 此玩家 点击任意实体 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerInputKeyClick`](pages/apis/componentevent.md#objectevent-playerinputkeyclick) | 当 此玩家 点击 按键 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>vkey 事件中的按键<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerInputKeyDown`](pages/apis/componentevent.md#objectevent-playerinputkeydown) | 当 此玩家 按下 按键 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>vkey 事件中的按键<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerInputKeyUp`](pages/apis/componentevent.md#objectevent-playerinputkeyup) | 当 此玩家 抬起 按键 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>vkey 事件中的按键<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerInputKeyOnPress`](pages/apis/componentevent.md#objectevent-playerinputkeyonpress) | 当 此玩家 长按 按键 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>vkey 事件中的按键<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerNewInputContent`](pages/apis/componentevent.md#objectevent-playernewinputcontent) | 此玩家发送聊天信息 | content 事件中的字符串<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectMotionStateChange`](pages/apis/componentevent.md#objectevent-objectmotionstatechange) | 当 此玩家进入运动状态 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>playermotion 玩家行为动作<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectMotionStateChangeEnd`](pages/apis/componentevent.md#objectevent-objectmotionstatechangeend) | 当 此玩家离开运动状态 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>playermotion 玩家行为动作<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerAddItem`](pages/apis/componentevent.md#objectevent-playeradditem) | 当 此玩家获得道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerUseItem`](pages/apis/componentevent.md#objectevent-playeruseitem) | 当 此玩家开始使用道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerChargeItemBegin`](pages/apis/componentevent.md#objectevent-playerchargeitembegin) | 当 此玩家开始蓄力道具 | defaultvalue 自定义数值数据<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerConsumeItem`](pages/apis/componentevent.md#objectevent-playerconsumeitem) | 当 此玩家消耗道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerPickUpItem`](pages/apis/componentevent.md#objectevent-playerpickupitem) | 当 此玩家拾取道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerChargeItemEnd`](pages/apis/componentevent.md#objectevent-playerchargeitemend) | 当 此玩家结束蓄力道具 | defaultvalue 自定义数值数据<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerShortcutChange`](pages/apis/componentevent.md#objectevent-playershortcutchange) | 当 此玩家 快捷栏的 发生改变 | ShortCutIdx 事件中的快捷栏<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerShortcutAddItem`](pages/apis/componentevent.md#objectevent-playershortcutadditem) | 当 此玩家 快捷栏的 放入道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerShortcutRemItem`](pages/apis/componentevent.md#objectevent-playershortcutremitem) | 当 此玩家 快捷栏的 取出道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerBackPackChange`](pages/apis/componentevent.md#objectevent-playerbackpackchange) | 当 此玩家 背包栏的 发生改变 | ShortCutIdx 事件中的快捷栏<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerBackPackAddItem`](pages/apis/componentevent.md#objectevent-playerbackpackadditem) | 当 此玩家 背包栏的 放入道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerBackPackRemItem`](pages/apis/componentevent.md#objectevent-playerbackpackremitem) | 当 此玩家 背包栏的 取出道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerEquipChange`](pages/apis/componentevent.md#objectevent-playerequipchange) | 当 此玩家 装备栏的 发生改变 | ShortCutIdx 事件中的快捷栏<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerEquipAddItem`](pages/apis/componentevent.md#objectevent-playerequipadditem) | 当 此玩家 装备栏的 放入道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerEquipRemItem`](pages/apis/componentevent.md#objectevent-playerequipremitem) | 当 此玩家 装备栏的 取出道具 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerEquipOn`](pages/apis/componentevent.md#objectevent-playerequipon) | 当 此玩家 穿上 装备 | ShortCutIdx 事件中的快捷栏<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerEquipOff`](pages/apis/componentevent.md#objectevent-playerequipoff) | 当 此玩家 脱下 装备 | ShortCutIdx 事件中的快捷栏<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerRevive`](pages/apis/componentevent.md#objectevent-playerrevive) | 此玩家复活 | defaultvalue 自定义数值数据<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerMoveOneBlockSize`](pages/apis/componentevent.md#objectevent-playermoveoneblocksize) | 此玩家移动 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.PlayerInvateFriend`](pages/apis/componentevent.md#objectevent-playerinvatefriend) | 此玩家邀请好友 | eventobjid 触发事件的对象<br>x,y,z 事件中的位置<br>toobjid 事件中的目标对象<br>eventworldid 事件中的星球 |
| [`ObjectEvent.PlayerSelectShortcut`](pages/apis/componentevent.md#objectevent-playerselectshortcut) | 此玩家选中快捷栏 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>eventworldid 事件中星球 |
### 方块

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`ObjectEvent.BlockAdd`](pages/apis/componentevent.md#objectevent-blockadd) | 此类方块被创建 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockClicked`](pages/apis/componentevent.md#objectevent-blockclicked) | 当此类方块被被点击 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>actorid 触发事件的生物类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockRemove`](pages/apis/componentevent.md#objectevent-blockremove) | 当此类方块被被破坏 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>actorid 触发事件的生物类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockDigBegin`](pages/apis/componentevent.md#objectevent-blockdigbegin) | 当此类方块被被挖掘 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>actorid 触发事件的生物类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockDigEnd`](pages/apis/componentevent.md#objectevent-blockdigend) | 当此类方块被被挖掘完毕 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>actorid 触发事件的生物类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockDigCancel`](pages/apis/componentevent.md#objectevent-blockdigcancel) | 当此类方块被被挖掘中断 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>actorid 触发事件的生物类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.OnInteract`](pages/apis/componentevent.md#objectevent-oninteract) | 当此类方块开关状态发生改变 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockChangeColor`](pages/apis/componentevent.md#objectevent-blockchangecolor) | 当此类方块颜色发生改变 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockChangeDir`](pages/apis/componentevent.md#objectevent-blockchangedir) | 当此类方块方向发生改变 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockContainerChange`](pages/apis/componentevent.md#objectevent-blockcontainerchange) | 当 储存容器 内 发生改变 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>itemid 事件中的道具类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockContainerPutIn`](pages/apis/componentevent.md#objectevent-blockcontainerputin) | 当 储存容器 内 放入道具 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>itemid 事件中的道具类型<br>eventworldid 事件中的星球 |
| [`ObjectEvent.BlockContainerTakeOut`](pages/apis/componentevent.md#objectevent-blockcontainertakeout) | 当 储存容器 内 取出道具 | x,y,z 事件中的位置<br>blockid 事件中的方块类型<br>itemid 事件中的道具类型<br>eventworldid 事件中的星球 |
### 对象

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`ObjectEvent.OnPropertyChange`](pages/apis/componentevent.md#objectevent-onpropertychange) | 当对象的当前组件属性发生改变 | 无 |
| [`ObjectEvent.ObjectPlayAnim`](pages/apis/componentevent.md#objectevent-objectplayanim) | 当此对象播放动画时 | eventobjid 触发事件的对象<br>actorid 触发事件的生物类型<br>x,y,z 事件中的位置 |
### 角色

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`ObjectEvent.ObjectCollideByPlayer`](pages/apis/componentevent.md#objectevent-objectcollidebyplayer) | 当 此角色和任意玩家 碰撞开始 | EventObjType<br>ToolObjType<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectCollideByMob`](pages/apis/componentevent.md#objectevent-objectcollidebymob) | 当 此角色和任意生物 碰撞开始 | EventObjType<br>ToolObjType<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectCollideByMissile`](pages/apis/componentevent.md#objectevent-objectcollidebymissile) | 当 此角色和任意投掷物 碰撞开始 | EventObjType<br>ToolObjType<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectCollideByDropItem`](pages/apis/componentevent.md#objectevent-objectcollidebydropitem) | 当 此角色和任意掉落物 碰撞开始 | EventObjType<br>ToolObjType<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectCollideByEntity`](pages/apis/componentevent.md#objectevent-objectcollidebyentity) | 当 此角色和任意实体 碰撞开始 | EventObjType<br>ToolObjType<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectCollideByAreaObj`](pages/apis/componentevent.md#objectevent-objectcollidebyareaobj) | 当 此角色和任意区域 碰撞开始 | EventObjType<br>ToolObjType<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectBeClick`](pages/apis/componentevent.md#objectevent-objectbeclick) | 此角色被玩家点击 | actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectBeHurt`](pages/apis/componentevent.md#objectevent-objectbehurt) | 当 此角色 受到伤害 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>hurtlv 事件中的伤害值<br>hurttype 伤害类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectDie`](pages/apis/componentevent.md#objectevent-objectdie) | 当 此角色 被击败 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectAttack`](pages/apis/componentevent.md#objectevent-objectattack) | 当 此角色开始攻击 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectAttackHit`](pages/apis/componentevent.md#objectevent-objectattackhit) | 当 此角色攻击命中 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectDefeat`](pages/apis/componentevent.md#objectevent-objectdefeat) | 当 此角色击败目标 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectDamage`](pages/apis/componentevent.md#objectevent-objectdamage) | 当 此角色造成伤害 | defaultvalue 自定义数值数据<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>hurtlv 事件中的伤害值<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectAddBuff`](pages/apis/componentevent.md#objectevent-objectaddbuff) | 当 此角色获得 状态 | buff<br>buffid 事件中的状态效果<br>bufflvl<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectRemoveBuff`](pages/apis/componentevent.md#objectevent-objectremovebuff) | 当 此角色失去 状态 | buff<br>buffid 事件中的状态效果<br>bufflvl<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectAttrStateChange`](pages/apis/componentevent.md#objectevent-objectattrstatechange) | 当此角色权限改变 | attstateType<br>attstateValue<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectChangeAttr`](pages/apis/componentevent.md#objectevent-objectchangeattr) | 当此角色属性改变 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>playerattr 玩家属性<br>playerattrval 玩家属性值<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectMountActor`](pages/apis/componentevent.md#objectevent-objectmountactor) | 此角色骑乘 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |
| [`ObjectEvent.ObjectDismountActor`](pages/apis/componentevent.md#objectevent-objectdismountactor) | 此角色取消骑乘 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>targetactorid 事件中的目标生物类型<br>toobjid 事件中的目标对象<br>eventworldid 事件中星球 |

## 触发器事件管理

### 游戏

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.GroupWeatherChanged`](pages/apis/triggerevent.md#triggerevent-groupweatherchanged) | 当地形组的天气改变 | weathergroupid 事件中的天气组 |
| [`TriggerEvent.GameStart`](pages/apis/triggerevent.md#triggerevent-gamestart) | 游戏创建 | 无 |
| [`TriggerEvent.GameHour`](pages/apis/triggerevent.md#triggerevent-gamehour) | 游戏时间 | hour 小时 |
| [`TriggerEvent.MinitimerChange`](pages/apis/triggerevent.md#triggerevent-minitimerchange) | 任意计时器改变 | timerid 计时器ID<br>timername 计时器名称<br>timertime 计时器时间 |
| [`TriggerEvent.CraftEnd`](pages/apis/triggerevent.md#triggerevent-craftend) | 配方合成完毕 | craftid 事件中的配方ID<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>actorid 触发事件的生物类型(玩家对象没有此参数)<br>eventobjid 触发事件的对象(第一个放入道具的对象)<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.TimelineStart`](pages/apis/triggerevent.md#triggerevent-timelinestart) | 当 剧情动画 开始 | customdata 动画ID<br>defaultvalue 开始时间<br>second 结束时间<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.TimelineStop`](pages/apis/triggerevent.md#triggerevent-timelinestop) | 当 剧情动画 结束 | customdata 动画ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.FurnaceBegin`](pages/apis/triggerevent.md#triggerevent-furnacebegin) | 当 熔炼 开始 | furanceid 事件中的熔炼ID<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
| [`TriggerEvent.FurnaceEnd`](pages/apis/triggerevent.md#triggerevent-furnaceend) | 当 熔炼 结束 | furanceid 事件中的熔炼ID<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
### 玩家

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.PlayerRevive`](pages/apis/triggerevent.md#triggerevent-playerrevive) | 玩家复活 | defaultvalue 复活方式<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerMoveOneBlockSize`](pages/apis/triggerevent.md#triggerevent-playermoveoneblocksize) | 玩家移动 | eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerSelectShortcut`](pages/apis/triggerevent.md#triggerevent-playerselectshortcut) | 玩家选中快捷栏 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerInvateFriend`](pages/apis/triggerevent.md#triggerevent-playerinvatefriend) | 玩家邀请好友 | eventobjid 触发事件的玩家<br>x,y,z 事件中的位置<br>toobjid 事件中的目标对象<br>eventworldid 事件中的星球 |
| [`TriggerEvent.GameAnyPlayerEnterGame`](pages/apis/triggerevent.md#triggerevent-gameanyplayerentergame) | 当 玩家 进入游戏 | eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.GameAnyPlayerLeaveGame`](pages/apis/triggerevent.md#triggerevent-gameanyplayerleavegame) | 当 玩家 离开游戏 | eventobjid 触发事件的玩家<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
| [`TriggerEvent.GameAnyPlayerVictory`](pages/apis/triggerevent.md#triggerevent-gameanyplayervictory) | 当 玩家 游戏胜利 | eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.GameAnyPlayerDefeat`](pages/apis/triggerevent.md#triggerevent-gameanyplayerdefeat) | 当 玩家 游戏失败 | eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerClickBlock`](pages/apis/triggerevent.md#triggerevent-playerclickblock) | 当 玩家 点击任意方块 | blockid 事件中的方块类型<br>eventobjid 触发事件的玩家<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
| [`TriggerEvent.PlayerClickPlayer`](pages/apis/triggerevent.md#triggerevent-playerclickplayer) | 当 玩家 点击任意玩家 | eventobjid 触发事件的玩家<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerClickMob`](pages/apis/triggerevent.md#triggerevent-playerclickmob) | 当 玩家 点击任意生物 | eventobjid 触发事件的玩家<br>toobjid 事件中的目标生物<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerClickProjectile`](pages/apis/triggerevent.md#triggerevent-playerclickprojectile) | 当 玩家 点击任意投掷物 | eventobjid 触发事件的玩家<br>toobjid 事件中的目标投掷物<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerClickDropItem`](pages/apis/triggerevent.md#triggerevent-playerclickdropitem) | 当 玩家 点击任意掉落物 | eventobjid 触发事件的玩家<br>toobjid 事件中的目标掉落物<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerClickEntity`](pages/apis/triggerevent.md#triggerevent-playerclickentity) | 当 玩家 点击任意实体 | eventobjid 触发事件的玩家<br>toobjid 事件中的目标实体<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerInputKeyClick`](pages/apis/triggerevent.md#triggerevent-playerinputkeyclick) | 当 任意玩家 点击 按键 | vkey 事件中的按键<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerInputKeyDown`](pages/apis/triggerevent.md#triggerevent-playerinputkeydown) | 当 任意玩家 按下 按键 | vkey 事件中的按键<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerInputKeyUp`](pages/apis/triggerevent.md#triggerevent-playerinputkeyup) | 当 任意玩家 抬起 按键 | vkey 事件中的按键<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerInputKeyOnPress`](pages/apis/triggerevent.md#triggerevent-playerinputkeyonpress) | 当 任意玩家 长按 按键 | vkey 事件中的按键<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerNewInputContent`](pages/apis/triggerevent.md#triggerevent-playernewinputcontent) | 玩家发送聊天信息 | content 事件中的字符串<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerGunAction`](pages/apis/triggerevent.md#triggerevent-playergunaction) | 当玩家持枪状态改变时 | gunAction 枪械动作<br>gunState 枪械状态<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventobjid 触发事件的玩家<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerMotionStateChange`](pages/apis/triggerevent.md#triggerevent-playermotionstatechange) | 当 玩家进入运动状态 | playermotion 玩家行为动作<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerMotionStateChangeEnd`](pages/apis/triggerevent.md#triggerevent-playermotionstatechangeend) | 当 玩家离开运动状态 | playermotion 玩家行为动作<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerAddItem`](pages/apis/triggerevent.md#triggerevent-playeradditem) | 当 玩家 获得道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerUseItem`](pages/apis/triggerevent.md#triggerevent-playeruseitem) | 当 玩家 开始使用道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerChargeItemBegin`](pages/apis/triggerevent.md#triggerevent-playerchargeitembegin) | 当 玩家 开始蓄力道具 | defaultvalue 进度值<br>eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerConsumeItem`](pages/apis/triggerevent.md#triggerevent-playerconsumeitem) | 当 玩家 消耗道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerPickUpItem`](pages/apis/triggerevent.md#triggerevent-playerpickupitem) | 当 玩家 拾取道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerDiscardItem`](pages/apis/triggerevent.md#triggerevent-playerdiscarditem) | 当 玩家 丢弃道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerChargeItemEnd`](pages/apis/triggerevent.md#triggerevent-playerchargeitemend) | 当 玩家 结束蓄力道具 | defaultvalue 进度值<br>eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerShortcutChange`](pages/apis/triggerevent.md#triggerevent-playershortcutchange) | 当 玩家的 快捷栏 发生改变 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量(小于0是减少)<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerShortcutAddItem`](pages/apis/triggerevent.md#triggerevent-playershortcutadditem) | 当 玩家的 快捷栏 放入道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerShortcutRemItem`](pages/apis/triggerevent.md#triggerevent-playershortcutremitem) | 当 玩家的 快捷栏 取出道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerBackPackChange`](pages/apis/triggerevent.md#triggerevent-playerbackpackchange) | 当 玩家的 背包栏 发生改变 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerBackPackAddItem`](pages/apis/triggerevent.md#triggerevent-playerbackpackadditem) | 当 玩家的 背包栏 放入道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerBackPackRemItem`](pages/apis/triggerevent.md#triggerevent-playerbackpackremitem) | 当 玩家的 背包栏 取出道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerEquipChange`](pages/apis/triggerevent.md#triggerevent-playerequipchange) | 当 玩家的 装备栏 发生改变 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerEquipAddItem`](pages/apis/triggerevent.md#triggerevent-playerequipadditem) | 当 玩家的 装备栏 放入道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerEquipRemItem`](pages/apis/triggerevent.md#triggerevent-playerequipremitem) | 当 玩家的 装备栏 取出道具 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerEquipOn`](pages/apis/triggerevent.md#triggerevent-playerequipon) | 当 玩家 穿上 装备 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerEquipOff`](pages/apis/triggerevent.md#triggerevent-playerequipoff) | 当 玩家 脱下 装备 | eventobjid 触发事件的玩家<br>itemid 事件中的道具类型<br>itemix 事件中的格子ID<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerOpenInnerView`](pages/apis/triggerevent.md#triggerevent-playeropeninnerview) | 当 任意玩家 打开 游戏 内部页面 界面 | CustomUI 事件中的界面(InnerPopUpview枚举值)<br>eventobjid 触发事件的玩家<br>x,y,z 事件中的位置<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerCloseInnerView`](pages/apis/triggerevent.md#triggerevent-playercloseinnerview) | 当 任意玩家 关闭 游戏 内部页面 界面 | CustomUI 事件中的界面(InnerPopUpview枚举值)<br>eventobjid 触发事件的玩家<br>x,y,z 事件中的位置<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerUseBullet`](pages/apis/triggerevent.md#triggerevent-playerusebullet) | 当玩家持枪单次开火时 | eventobjid 触发事件的对象<br>x,y,z 事件中的位置<br>eventworldid 事件中的星球<br>itemnum 事件中的道具数量 |
### 方块

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.BlockAdd`](pages/apis/triggerevent.md#triggerevent-blockadd) | 方块被创建 | blockid 事件中的方块类型<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>defaultvalue 方块data数据 |
| [`TriggerEvent.BlockRemove`](pages/apis/triggerevent.md#triggerevent-blockremove) | 当 方块 被被破坏 | blockid 事件中的方块类型<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>defaultvalue 方块data数据 |
| [`TriggerEvent.BlockDigBegin`](pages/apis/triggerevent.md#triggerevent-blockdigbegin) | 当 方块 被被挖掘 | blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>actorid 触发事件的生物类型(玩家没有此参数) |
| [`TriggerEvent.BlockDigEnd`](pages/apis/triggerevent.md#triggerevent-blockdigend) | 当 方块 被被挖掘完毕 | blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>actorid 触发事件的生物类型(玩家没有此参数) |
| [`TriggerEvent.BlockDigCancel`](pages/apis/triggerevent.md#triggerevent-blockdigcancel) | 当 方块 被被挖掘中断 | blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>actorid 触发事件的生物类型(玩家没有此参数) |
| [`TriggerEvent.BlockTrigger`](pages/apis/triggerevent.md#triggerevent-blocktrigger) | 当 方块 开关状态 发生改变 | blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
| [`TriggerEvent.BlockChangeColor`](pages/apis/triggerevent.md#triggerevent-blockchangecolor) | 当 方块 颜色 发生改变 | actorid 触发事件的生物类型(玩家没有此参数)<br>blockid 事件中的方块类型<br>eventobjid 触发事件的对象<br>eventworldid 事件中的星球<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
| [`TriggerEvent.BlockContainerChange`](pages/apis/triggerevent.md#triggerevent-blockcontainerchange) | 当 储存容器 内 发生改变 | blockid 事件中的方块类型<br>eventworldid 事件中的星球<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z |
| [`TriggerEvent.BlockContainerPutIn`](pages/apis/triggerevent.md#triggerevent-blockcontainerputin) | 当 储存容器 内 放入道具 | blockid 事件中的方块类型<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.BlockContainerTakeOut`](pages/apis/triggerevent.md#triggerevent-blockcontainertakeout) | 当 储存容器 内 取出道具 | blockid 事件中的方块类型<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
### 界面

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.UILostFocus`](pages/apis/triggerevent.md#triggerevent-uilostfocus) | 玩家在界面输入字符串 | CustomUI 事件中的界面<br>content 事件中的字符串<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UISpineComplete`](pages/apis/triggerevent.md#triggerevent-uispinecomplete) | 当前界面的 元件 动画装载器播放完毕 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIShow`](pages/apis/triggerevent.md#triggerevent-uishow) | 当前界面被打开 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIHide`](pages/apis/triggerevent.md#triggerevent-uihide) | 当前界面被关闭 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIButtonClick`](pages/apis/triggerevent.md#triggerevent-uibuttonclick) | 当前界面的元件被点击 | CustomUI 事件中的界面<br>content 事件中的字符串<br>customdata 自定义字符串数据<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIButtonTouchBegin`](pages/apis/triggerevent.md#triggerevent-uibuttontouchbegin) | 当前界面的元件被按下 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIButtonTouchEnd`](pages/apis/triggerevent.md#triggerevent-uibuttontouchend) | 当前界面的元件被抬起 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIButtonLongPress`](pages/apis/triggerevent.md#triggerevent-uibuttonlongpress) | 当前界面的元件被长按 | CustomUI 事件中的界面<br>content 事件中的字符串<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIGLoader3DTouchClick`](pages/apis/triggerevent.md#triggerevent-uigloader3dtouchclick) | 当前界面的元件被点击 | CustomUI 事件中的界面<br>content 事件中的字符串<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIGLoader3DTouchBegin`](pages/apis/triggerevent.md#triggerevent-uigloader3dtouchbegin) | 当前界面的元件被按下 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIGLoader3DTouchEnd`](pages/apis/triggerevent.md#triggerevent-uigloader3dtouchend) | 当前界面的元件被抬起 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIGLoader3DLongPress`](pages/apis/triggerevent.md#triggerevent-uigloader3dlongpress) | 当前界面的元件被长按 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIScrollPaneTouchBegin`](pages/apis/triggerevent.md#triggerevent-uiscrollpanetouchbegin) | 当前界面的触摸滑动开始%2 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIScrollPaneTouchEnd`](pages/apis/triggerevent.md#triggerevent-uiscrollpanetouchend) | 当前界面的触摸滑动结束%2 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.UIScrollPaneScrollEnd`](pages/apis/triggerevent.md#triggerevent-uiscrollpanescrollend) | 当前界面的惯性滑动结束%2 | CustomUI 事件中的界面<br>uielement 事件中的元件<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
### 特效

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.ParticlePosOnCreate`](pages/apis/triggerevent.md#triggerevent-particleposoncreate) | 当 特效 创建在任意位置 | effectid 事件中的特效<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ParticleObjectOnCreate`](pages/apis/triggerevent.md#triggerevent-particleobjectoncreate) | 当 特效 创建在实体 | effectid 事件中的特效<br>eventobjid 触发事件的实体<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ParticlePlayerOnCreate`](pages/apis/triggerevent.md#triggerevent-particleplayeroncreate) | 当 特效 创建在任意玩家 | effectid 事件中的特效<br>eventobjid 触发事件的玩家<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ParticleMobOnCreate`](pages/apis/triggerevent.md#triggerevent-particlemoboncreate) | 当 特效 创建在任意生物 | effectid 事件中的特效<br>eventobjid 触发事件的生物<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ParticleProjectileOnCreate`](pages/apis/triggerevent.md#triggerevent-particleprojectileoncreate) | 当 特效 创建在任意投掷物 | effectid 事件中的特效<br>eventobjid 触发事件的投掷物<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ParticleItemOnCreate`](pages/apis/triggerevent.md#triggerevent-particleitemoncreate) | 当 特效 创建在任意掉落物 | effectid 事件中的特效<br>eventobjid 触发事件的掉落物<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ParticleEntityOnCreate`](pages/apis/triggerevent.md#triggerevent-particleentityoncreate) | 当 特效 创建在任意实体 | effectid 事件中的特效<br>eventobjid 触发事件的实体<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
### 开发者

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.DeveloperBuyItem`](pages/apis/triggerevent.md#triggerevent-developerbuyitem) | 任意玩家购买或提取开发者商店道具 | itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>customdata 道具预制id(不是则没有)<br>eventobjid 触发事件的对象<br>x,y,z 事件中的位置<br>eventworldid 事件中的星球 |
### 对象

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.PlayerCollideToPlayer`](pages/apis/triggerevent.md#triggerevent-playercollidetoplayer) | 当 任意玩家和任意玩家 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerCollideToMob`](pages/apis/triggerevent.md#triggerevent-playercollidetomob) | 当 任意玩家和任意生物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerCollideToMissile`](pages/apis/triggerevent.md#triggerevent-playercollidetomissile) | 当 任意玩家和任意投掷物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerCollideToDropItem`](pages/apis/triggerevent.md#triggerevent-playercollidetodropitem) | 当 任意玩家和任意掉落物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerCollideToEntity`](pages/apis/triggerevent.md#triggerevent-playercollidetoentity) | 当 任意玩家和任意实体 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerCollideToAreaObj`](pages/apis/triggerevent.md#triggerevent-playercollidetoareaobj) | 当 任意玩家和任意区域 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobCollideToPlayer`](pages/apis/triggerevent.md#triggerevent-mobcollidetoplayer) | 当 任意生物和任意玩家 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobCollideToMob`](pages/apis/triggerevent.md#triggerevent-mobcollidetomob) | 当 任意生物和任意生物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobCollideToMissile`](pages/apis/triggerevent.md#triggerevent-mobcollidetomissile) | 当 任意生物和任意投掷物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobCollideToDropItem`](pages/apis/triggerevent.md#triggerevent-mobcollidetodropitem) | 当 任意生物和任意掉落物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobCollideToEntity`](pages/apis/triggerevent.md#triggerevent-mobcollidetoentity) | 当 任意生物和任意实体 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobCollideToAreaObj`](pages/apis/triggerevent.md#triggerevent-mobcollidetoareaobj) | 当 任意生物和任意区域 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileCollideToPlayer`](pages/apis/triggerevent.md#triggerevent-missilecollidetoplayer) | 当 任意投掷物和任意玩家 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileCollideToMob`](pages/apis/triggerevent.md#triggerevent-missilecollidetomob) | 当 任意投掷物和任意生物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileCollideToMissile`](pages/apis/triggerevent.md#triggerevent-missilecollidetomissile) | 当 任意投掷物和任意投掷物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileCollideToDropItem`](pages/apis/triggerevent.md#triggerevent-missilecollidetodropitem) | 当 任意投掷物和任意掉落物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileCollideToEntity`](pages/apis/triggerevent.md#triggerevent-missilecollidetoentity) | 当 任意投掷物和任意实体 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileCollideToAreaObj`](pages/apis/triggerevent.md#triggerevent-missilecollidetoareaobj) | 当 任意投掷物和任意区域 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemCollideToPlayer`](pages/apis/triggerevent.md#triggerevent-dropitemcollidetoplayer) | 当 任意掉落物和任意玩家 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemCollideToMob`](pages/apis/triggerevent.md#triggerevent-dropitemcollidetomob) | 当 任意掉落物和任意生物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemCollideToMissile`](pages/apis/triggerevent.md#triggerevent-dropitemcollidetomissile) | 当 任意掉落物和任意投掷物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemCollideToDropItem`](pages/apis/triggerevent.md#triggerevent-dropitemcollidetodropitem) | 当 任意掉落物和任意掉落物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemCollideToEntity`](pages/apis/triggerevent.md#triggerevent-dropitemcollidetoentity) | 当 任意掉落物和任意实体 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemCollideToAreaObj`](pages/apis/triggerevent.md#triggerevent-dropitemcollidetoareaobj) | 当 任意掉落物和任意区域 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityCollideToPlayer`](pages/apis/triggerevent.md#triggerevent-entitycollidetoplayer) | 当 任意实体和任意玩家 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityCollideToMob`](pages/apis/triggerevent.md#triggerevent-entitycollidetomob) | 当 任意实体和任意生物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityCollideToMissile`](pages/apis/triggerevent.md#triggerevent-entitycollidetomissile) | 当 任意实体和任意投掷物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityCollideToDropItem`](pages/apis/triggerevent.md#triggerevent-entitycollidetodropitem) | 当 任意实体和任意掉落物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityCollideToEntity`](pages/apis/triggerevent.md#triggerevent-entitycollidetoentity) | 当 任意实体和任意实体 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityCollideToAreaObj`](pages/apis/triggerevent.md#triggerevent-entitycollidetoareaobj) | 当 任意实体和任意区域 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjCollideToPlayer`](pages/apis/triggerevent.md#triggerevent-areaobjcollidetoplayer) | 当 任意区域和任意玩家 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjCollideToMob`](pages/apis/triggerevent.md#triggerevent-areaobjcollidetomob) | 当 任意区域和任意生物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjCollideToMissile`](pages/apis/triggerevent.md#triggerevent-areaobjcollidetomissile) | 当 任意区域和任意投掷物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjCollideToDropItem`](pages/apis/triggerevent.md#triggerevent-areaobjcollidetodropitem) | 当 任意区域和任意掉落物 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjCollideToEntity`](pages/apis/triggerevent.md#triggerevent-areaobjcollidetoentity) | 当 任意区域和任意实体 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjCollideToAreaObj`](pages/apis/triggerevent.md#triggerevent-areaobjcollidetoareaobj) | 当 任意区域和任意区域 碰撞开始 | EventObjType 事件中的对象类型<br>ToolObjType 事件中的目标对象类型<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerAreaIn`](pages/apis/triggerevent.md#triggerevent-playerareain) | 当 任意玩家 进入 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerAreaOut`](pages/apis/triggerevent.md#triggerevent-playerareaout) | 当 任意玩家 离开 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobAreaIn`](pages/apis/triggerevent.md#triggerevent-mobareain) | 当 任意生物 进入 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobAreaOut`](pages/apis/triggerevent.md#triggerevent-mobareaout) | 当 任意生物 离开 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileAreaIn`](pages/apis/triggerevent.md#triggerevent-missileareain) | 当 任意投掷物 进入 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MissileAreaOut`](pages/apis/triggerevent.md#triggerevent-missileareaout) | 当 任意投掷物 离开 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>helperobjid<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemAreaIn`](pages/apis/triggerevent.md#triggerevent-dropitemareain) | 当 任意掉落物 进入 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.DropItemAreaOut`](pages/apis/triggerevent.md#triggerevent-dropitemareaout) | 当 任意掉落物 离开 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityAreaIn`](pages/apis/triggerevent.md#triggerevent-entityareain) | 当 任意实体 进入 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityAreaOut`](pages/apis/triggerevent.md#triggerevent-entityareaout) | 当 任意实体 离开 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjAreaIn`](pages/apis/triggerevent.md#triggerevent-areaobjareain) | 当 任意区域 进入 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjAreaOut`](pages/apis/triggerevent.md#triggerevent-areaobjareaout) | 当 任意区域 离开 区域 | areaid 事件中的区域ID<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobCreate`](pages/apis/triggerevent.md#triggerevent-mobcreate) | 当 任意生物 被创建 | actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.EntityCreate`](pages/apis/triggerevent.md#triggerevent-entitycreate) | 当 任意实体 被创建 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.AreaObjCreate`](pages/apis/triggerevent.md#triggerevent-areaobjcreate) | 当 任意区域 被创建 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
### 角色

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.PlayerBeHurt`](pages/apis/triggerevent.md#triggerevent-playerbehurt) | 当 任意玩家 受到伤害 | eventobjid 触发事件的对象<br>hurtlv 事件中的伤害值<br>toobjid 事件中的目标对象<br>hurttype 伤害类型(只有跌落伤害)<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerDie`](pages/apis/triggerevent.md#triggerevent-playerdie) | 当 任意玩家 被击败 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobBeHurt`](pages/apis/triggerevent.md#triggerevent-mobbehurt) | 当 任意生物 受到伤害 | actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>hurtlv 事件中的伤害值<br>toobjid 事件中的目标对象<br>hurttype 伤害类型(目前只有跌落伤害)<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobDie`](pages/apis/triggerevent.md#triggerevent-mobdie) | 当 任意生物 被击败 | actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>helperobjid 发射者(目标对象是投掷物才有值)<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerAttack`](pages/apis/triggerevent.md#triggerevent-playerattack) | 当 任意玩家 开始攻击 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerAttackHit`](pages/apis/triggerevent.md#triggerevent-playerattackhit) | 当 任意玩家 攻击命中 | eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerDefeatActor`](pages/apis/triggerevent.md#triggerevent-playerdefeatactor) | 当 任意玩家 击败目标 | eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerDamageActor`](pages/apis/triggerevent.md#triggerevent-playerdamageactor) | 当 任意玩家 造成伤害 | defaultvalue 值包含1头部伤害+值包含2触发器伤害<br>eventobjid 触发事件的对象<br>hurtlv 事件中的伤害值<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobAttack`](pages/apis/triggerevent.md#triggerevent-mobattack) | 当 任意生物 开始攻击 | actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型(生物对象才有值)<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobAttackHit`](pages/apis/triggerevent.md#triggerevent-mobattackhit) | 当 任意生物 攻击命中 | actorid 触发事件的生物类型<br>defaultvalue 是否攻击头部(值等于1)<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobBeat`](pages/apis/triggerevent.md#triggerevent-mobbeat) | 当 任意生物 击败目标 | actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobDamage`](pages/apis/triggerevent.md#triggerevent-mobdamage) | 当 任意生物 造成伤害 | actorid 触发事件的生物类型<br>defaultvalue 是否头部伤害(值等于1)<br>eventobjid 触发事件的对象<br>hurtlv 事件中的伤害值<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerAddBuff`](pages/apis/triggerevent.md#triggerevent-playeraddbuff) | 当 任意玩家 获得 状态 | buff 事件中的状态效果<br>buffid 事件中的状态效果ID<br>bufflvl 事件中的状态效果等级<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerRemoveBuff`](pages/apis/triggerevent.md#triggerevent-playerremovebuff) | 当 任意玩家 失去 状态 | buff 事件中的状态效果<br>buffid 事件中的状态效果ID<br>bufflvl 事件中的状态效果等级<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobAddBuff`](pages/apis/triggerevent.md#triggerevent-mobaddbuff) | 当 任意生物 获得 状态 | actorid 触发事件的生物类型<br>buff 事件中的状态效果<br>buffid 事件中的状态效果ID<br>bufflvl 事件中的状态效果等级<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobRemoveBuff`](pages/apis/triggerevent.md#triggerevent-mobremovebuff) | 当 任意生物 失去 状态 | actorid 触发事件的生物类型<br>buff 事件中的状态效果<br>buffid 事件中的状态效果ID<br>bufflvl 事件中的状态效果等级<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerChangeAttr`](pages/apis/triggerevent.md#triggerevent-playerchangeattr) | 当 任意玩家 的属性改变 | defaultvalue 改变的属性值<br>playerattr 玩家属性<br>playerattrval 玩家属性值<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobChangeAttr`](pages/apis/triggerevent.md#triggerevent-mobchangeattr) | 当 任意生物 的属性改变 | actorid 触发事件的生物类型<br>actorattr 生物属性<br>actorattrval 生物属性值<br>defaultvalue 改变的属性值<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ActorPickupActor`](pages/apis/triggerevent.md#triggerevent-actorpickupactor) | 当角色举起角色 | pickupType 举起或放下类型(RolePickupType)<br>eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerModelChange`](pages/apis/triggerevent.md#triggerevent-playermodelchange) | 当 任意玩家 的主模型改变 | eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobModelChange`](pages/apis/triggerevent.md#triggerevent-mobmodelchange) | 当 任意生物 的主模型改变 | actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerAttrStateChange`](pages/apis/triggerevent.md#triggerevent-playerattrstatechange) | 当 任意玩家权限发生改变 | attstateType 权限类型<br>attstateValue 权限开关(boll)<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobAttrStateChange`](pages/apis/triggerevent.md#triggerevent-mobattrstatechange) | 当 任意生物权限发生改变 | attstateType 权限类型<br>attstateValue 权限开关(boll)<br>eventobjid 触发事件的对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerMountActor`](pages/apis/triggerevent.md#triggerevent-playermountactor) | 当任意玩家 骑乘坐骑/载具 | eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobMountActor`](pages/apis/triggerevent.md#triggerevent-mobmountactor) | 当任意生物 骑乘坐骑/载具 | eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.PlayerDismountActor`](pages/apis/triggerevent.md#triggerevent-playerdismountactor) | 当 任意玩家 取消骑乘 | eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.MobDismountActor`](pages/apis/triggerevent.md#triggerevent-mobdismountactor) | 当 任意生物 取消骑乘 | eventobjid 触发事件的对象<br>toobjid 事件中的目标对象<br>targetactorid 事件中的目标生物类型<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
### 投掷物

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.MissileCreate`](pages/apis/triggerevent.md#triggerevent-missilecreate) | 投掷物创建 | itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>actorid 触发事件的生物类型<br>eventobjid 触发事件的对象<br>helperobjid<br>toobjid 事件中的目标对象<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ProjectileHitBlock`](pages/apis/triggerevent.md#triggerevent-projectilehitblock) | 当 投掷物 击中 任意方块 | blockid 事件中的方块类型<br>defaultvalue 被命中对象类型（内部用于事件分流）<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>helperobjid 发射投掷物的对象<br>actorid 发射投掷物的生物类型<br>eventobjid 被命中的对象<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ProjectileHitPlayer`](pages/apis/triggerevent.md#triggerevent-projectilehitplayer) | 当 投掷物 击中 任意玩家 | defaultvalue 被命中对象类型（内部用于事件分流）<br>eventobjid 被命中的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>toobjid 命中的投掷物对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>helperobjid 发射投掷物的对象<br>actorid 发射投掷物的生物类型<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ProjectileHitMob`](pages/apis/triggerevent.md#triggerevent-projectilehitmob) | 当 投掷物 击中 任意生物 | defaultvalue 被命中对象类型（内部用于事件分流）<br>eventobjid 被命中的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>toobjid 命中的投掷物对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>helperobjid 发射投掷物的对象<br>targetactorid 事件中的目标生物类型<br>actorid 发射投掷物的生物类型<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ProjectileHitProj`](pages/apis/triggerevent.md#triggerevent-projectilehitproj) | 当 投掷物 击中 任意投掷物 | defaultvalue 被命中对象类型（内部用于事件分流）<br>eventobjid 被命中的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>toobjid 命中的投掷物对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>helperobjid 发射投掷物的对象<br>actorid 发射投掷物的生物类型<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ProjectileHitItem`](pages/apis/triggerevent.md#triggerevent-projectilehititem) | 当 投掷物 击中 任意掉落物 | defaultvalue 被命中对象类型（内部用于事件分流）<br>eventobjid 被命中的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>toobjid 命中的投掷物对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>helperobjid 发射投掷物的对象<br>actorid 发射投掷物的生物类型<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ProjectileHitEntity`](pages/apis/triggerevent.md#triggerevent-projectilehitentity) | 当 投掷物 击中 任意实体 | defaultvalue 被命中对象类型（内部用于事件分流）<br>eventobjid 被命中的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>toobjid 命中的投掷物对象<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>helperobjid 发射投掷物的对象<br>actorid 发射投掷物的生物类型<br>eventworldid 事件中的星球 |
### 掉落物

| 事件名 | 描述 | 传参 |
|---|---|---|
| [`TriggerEvent.ItemCreate`](pages/apis/triggerevent.md#triggerevent-itemcreate) | 当掉落物创建 | defaultvalue 道具创建方式<br>eventobjid 触发事件的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |
| [`TriggerEvent.ItemDisappear`](pages/apis/triggerevent.md#triggerevent-itemdisappear) | 当 掉落物 消失 | eventobjid 触发事件的对象<br>itemid 事件中的道具类型<br>itemnum 事件中的道具数量<br>x 事件中位置X<br>y 事件中位置Y<br>z 事件中位置Z<br>eventworldid 事件中的星球 |

