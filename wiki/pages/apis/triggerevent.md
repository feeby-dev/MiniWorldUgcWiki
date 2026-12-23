> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/triggerevent.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="触发器事件管理"></a>
## 触发器事件管理

**添加监听函数调用方式参考：[**`组件函数`**](../introduction/componentapi.md#addtriggerevent)**

> **注意：事件中参数如果是nil，则可以用 CurEventParam 来替代获取，字段名如下：**
> - CurEventParam.EventTargetPos 事件中的位置
> - CurEventParam.EventBuff 事件中的状态效果
> - CurEventParam.EventTargetEffect 事件中的特效
> - CurEventParam.EventTargetBlock 事件中的方块类型
> - CurEventParam.EventShortCutIdx 事件中的快捷栏
> - CurEventParam.EquipItemPos 事件中的装备栏
> - CurEventParam.EventElementID 事件中的元件
> - CurEventParam.EventUIID 事件中的界面
> - CurEventParam.EventString 事件中的字符串
> - CurEventParam.SelectUIID 当前编辑的界面
> - CurEventParam.EventAreaid 事件中的区域
> - CurEventParam.Hurtlv 事件中伤害值
> - CurEventParam.TriggerByPlayer 触发事件的玩家
> - CurEventParam.EventTargetPlayer 事件中的目标玩家
> - CurEventParam.TriggerByCreature 触发事件的生物
> - CurEventParam.EventTargetCreature 事件中的目标生物
> - CurEventParam.Actorid 触发事件的生物类型
> - CurEventParam.targetactorid 事件中的目标生物类型
> - CurEventParam.EventTargetItemID 事件中的道具类型
> - CurEventParam.TriggerByMissile 触发事件的投射物
> - CurEventParam.EventTargetDropItem 事件中的掉落物
> - CurEventParam.Itemnum 事件中的道具数量
> - CurEventParam.eventworldid 事件中的星球

<a id="事件参数添加参数过滤"></a>
## 事件参数添加参数过滤

> **注意：部分高频率事件可以添加过滤参数用以提高执行效率，特别是云服房间。添加过滤之后将提高帧率。如果第三个参数传 nil 或者 ""，则不会进行过滤。**
> - self:AddTriggerEvent(TriggerEvent.PlayerAreaIn, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.PlayerAreaOut, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.MobAreaIn, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.MobAreaOut, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.MissileAreaIn, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.MissileAreaOut, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.DropItemAreaIn, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.DropItemAreaIn, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.DropItemAreaOut, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.EntityAreaIn, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.EntityAreaOut, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.EntityAreaOut, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.AreaObjAreaIn, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.AreaObjAreaOut, eventfunc,areaid) -- 自主修改 eventfunc 和 areaid
> - self:AddTriggerEvent(TriggerEvent.MobChangeAttr, eventfunc, RoleAttr.CurHp) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerChangeAttr, eventfunc, RoleAttr.CurHp) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.MinitimerChange, eventfunc, timerid) -- 自主修改 eventfunc 和 计时器ID
> - self:AddTriggerEvent(TriggerEvent.PlayerGunAction, eventfunc, GunState.Entry,GunAction.Equip) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.MobAttrStateChange, eventfunc, Ability.Walking) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerAttrStateChange, eventfunc, Ability.Walking) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerMotionStateChange, eventfunc, RoleMotion.Walk) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerMotionStateChangeEnd, eventfunc, RoleMotion.Walk) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerInputKeyDown, eventfunc, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerInputKeyOnPress, eventfunc, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerInputKeyUp, eventfunc, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.PlayerInputKeyClick, eventfunc, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddTriggerEvent(TriggerEvent.UIShow, eventfunc, uiid) -- 自主修改 eventfunc 和 uiid(界面ID)
> - self:AddTriggerEvent(TriggerEvent.UIHide, eventfunc, uiid) -- 自主修改 eventfunc 和 uiid(界面ID)
> - self:AddTriggerEvent(TriggerEvent.UIButtonClick, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIButtonTouchBegin, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIButtonTouchEnd, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIButtonLongPress, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UILostFocus, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UISpineComplete, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIGLoader3DTouchBegin, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIGLoader3DTouchEnd, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIGLoader3DTouchClick, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIGLoader3DLongPress, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UISpineComplete, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIScrollPaneTouchBegin, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIScrollPaneTouchEnd, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)
> - self:AddTriggerEvent(TriggerEvent.UIScrollPaneScrollEnd, eventfunc, elementid) -- 自主修改 eventfunc 和 elementid(元件ID)

简单示例：

```lua
--这个脚本的作用是当玩家点击草块时，把草块变成钛合金
-- 官方定义的函数，不能修改变动
local Script = {}
-- 组件启动时调用
function Script:OnStart()
    -- 玩家点击方块事件
    self:AddTriggerEvent(TriggerEvent.PlayerClickBlock, self.Player_Click)
    --AddTriggerEvent(TriggerEvent.PlayerClickBlock是官方提供的事件监听，可以在wiki中查看更多的事件
    --self.Player_Click 是自定义的一个函数名，可以改成其他你喜欢的
end
-- 定义事件触发时的动作
function Script:Player_Click(event)
	local param = event.CurEventParam

    -- 玩家点击方块时，判断点的是否是草块
    if event.blockid == 100 then
        local success = Block:ReplaceBlock(452, event.x, event.y, event.z)
        -- Block:ReplaceBlock是官方提供的放置方块方法，可以在wiki中查看更多的方法
        -- local success 用来接收Block:ReplaceBlock运行后的结果，可以用来做是否成功放置的判断
    end
end
-- 官方定义的函数，不能修改变动
return Script
```

<a id="游戏"></a>
## 游戏

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.GroupWeatherChanged](#triggerevent-groupweatherchanged) | 当地形组的天气改变 |
| 1 | [TriggerEvent.GameStart](#triggerevent-gamestart) | 游戏创建 |
| 2 | [TriggerEvent.GameHour](#triggerevent-gamehour) | 游戏时间 |
| 3 | [TriggerEvent.MinitimerChange](#triggerevent-minitimerchange) | 任意计时器改变 |
| 4 | [TriggerEvent.CraftEnd](#triggerevent-craftend) | 配方合成完毕 |
| 5 | [TriggerEvent.TimelineStart](#triggerevent-timelinestart) | 当 剧情动画 开始 |
| 6 | [TriggerEvent.TimelineStop](#triggerevent-timelinestop) | 当 剧情动画 结束 |
| 7 | [TriggerEvent.FurnaceBegin](#triggerevent-furnacebegin) | 当 熔炼 开始 |
| 8 | [TriggerEvent.FurnaceEnd](#triggerevent-furnaceend) | 当 熔炼 结束 |

<a id="triggerevent-groupweatherchanged"></a>
### triggerevent-groupweatherchanged

- 事件描述： 当地形组的天气改变
- 事件名： **TriggerEvent.GroupWeatherChanged**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | weathergroupid | 事件中的天气组 |

<a id="triggerevent-gamestart"></a>
### triggerevent-gamestart

- 事件描述： 游戏创建
- 事件名： **TriggerEvent.GameStart**
- 事件传参： 无

<a id="triggerevent-gamehour"></a>
### triggerevent-gamehour

- 事件描述： 游戏时间
- 事件名： **TriggerEvent.GameHour**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | hour | 小时 |
  | second | 分钟 |
  | ticks | Tick |

<a id="triggerevent-minitimerchange"></a>
### triggerevent-minitimerchange

- 事件描述： 任意计时器改变
- 事件名： **TriggerEvent.MinitimerChange**
- 事件传参： 无

<a id="triggerevent-craftend"></a>
### triggerevent-craftend

- 事件描述： 配方合成完毕
- 事件名： **TriggerEvent.CraftEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | craftid | 事件中的配方ID |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-timelinestart"></a>
### triggerevent-timelinestart

- 事件描述： 当 剧情动画 开始
- 事件名： **TriggerEvent.TimelineStart**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | customdata | 自定义字符串数据 |
  | defaultvalue | 自定义数值数据 |
  | hour | 小时 |
  | second | 分钟 |
  | ticks | Tick |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-timelinestop"></a>
### triggerevent-timelinestop

- 事件描述： 当 剧情动画 结束
- 事件名： **TriggerEvent.TimelineStop**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | customdata | 自定义字符串数据 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-furnacebegin"></a>
### triggerevent-furnacebegin

- 事件描述： 当 熔炼 开始
- 事件名： **TriggerEvent.FurnaceBegin**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | furanceid | 事件中的熔炼ID |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="triggerevent-furnaceend"></a>
### triggerevent-furnaceend

- 事件描述： 当 熔炼 结束
- 事件名： **TriggerEvent.FurnaceEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | furanceid | 事件中的熔炼ID |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="玩家"></a>
## 玩家

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.PlayerRevive](#triggerevent-playerrevive) | 玩家复活 |
| 1 | [TriggerEvent.PlayerMoveOneBlockSize](#triggerevent-playermoveoneblocksize) | 玩家移动 |
| 2 | [TriggerEvent.PlayerSelectShortcut](#triggerevent-playerselectshortcut) | 玩家选中快捷栏 |
| 3 | [TriggerEvent.PlayerInvateFriend](#triggerevent-playerinvatefriend) | 玩家邀请好友 |
| 4 | [TriggerEvent.GameAnyPlayerEnterGame](#triggerevent-gameanyplayerentergame) | 当 玩家 进入游戏 |
| 5 | [TriggerEvent.GameAnyPlayerLeaveGame](#triggerevent-gameanyplayerleavegame) | 当 玩家 离开游戏 |
| 6 | [TriggerEvent.GameAnyPlayerVictory](#triggerevent-gameanyplayervictory) | 当 玩家 游戏胜利 |
| 7 | [TriggerEvent.GameAnyPlayerDefeat](#triggerevent-gameanyplayerdefeat) | 当 玩家 游戏失败 |
| 8 | [TriggerEvent.PlayerClickBlock](#triggerevent-playerclickblock) | 当 玩家 点击任意方块 |
| 9 | [TriggerEvent.PlayerClickPlayer](#triggerevent-playerclickplayer) | 当 玩家 点击任意玩家 |
| 10 | [TriggerEvent.PlayerClickMob](#triggerevent-playerclickmob) | 当 玩家 点击任意生物 |
| 11 | [TriggerEvent.PlayerClickProjectile](#triggerevent-playerclickprojectile) | 当 玩家 点击任意投掷物 |
| 12 | [TriggerEvent.PlayerClickDropItem](#triggerevent-playerclickdropitem) | 当 玩家 点击任意掉落物 |
| 13 | [TriggerEvent.PlayerClickEntity](#triggerevent-playerclickentity) | 当 玩家 点击任意实体 |
| 14 | [TriggerEvent.PlayerInputKeyClick](#triggerevent-playerinputkeyclick) | 当 任意玩家 点击 按键 |
| 15 | [TriggerEvent.PlayerInputKeyDown](#triggerevent-playerinputkeydown) | 当 任意玩家 按下 按键 |
| 16 | [TriggerEvent.PlayerInputKeyUp](#triggerevent-playerinputkeyup) | 当 任意玩家 抬起 按键 |
| 17 | [TriggerEvent.PlayerInputKeyOnPress](#triggerevent-playerinputkeyonpress) | 当 任意玩家 长按 按键 |
| 18 | [TriggerEvent.PlayerNewInputContent](#triggerevent-playernewinputcontent) | 玩家发送聊天信息 |
| 19 | [TriggerEvent.PlayerGunAction](#triggerevent-playergunaction) | 当玩家持枪状态改变时 |
| 20 | [TriggerEvent.PlayerMotionStateChange](#triggerevent-playermotionstatechange) | 当 玩家进入运动状态 |
| 21 | [TriggerEvent.PlayerMotionStateChangeEnd](#triggerevent-playermotionstatechangeend) | 当 玩家离开运动状态 |
| 22 | [TriggerEvent.PlayerAddItem](#triggerevent-playeradditem) | 当 玩家 获得道具 |
| 23 | [TriggerEvent.PlayerUseItem](#triggerevent-playeruseitem) | 当 玩家 开始使用道具 |
| 24 | [TriggerEvent.PlayerChargeItemBegin](#triggerevent-playerchargeitembegin) | 当 玩家 开始蓄力道具 |
| 25 | [TriggerEvent.PlayerConsumeItem](#triggerevent-playerconsumeitem) | 当 玩家 消耗道具 |
| 26 | [TriggerEvent.PlayerPickUpItem](#triggerevent-playerpickupitem) | 当 玩家 拾取道具 |
| 27 | [TriggerEvent.PlayerDiscardItem](#triggerevent-playerdiscarditem) | 当 玩家 丢弃道具 |
| 28 | [TriggerEvent.PlayerChargeItemEnd](#triggerevent-playerchargeitemend) | 当 玩家 结束蓄力道具 |
| 29 | [TriggerEvent.PlayerShortcutChange](#triggerevent-playershortcutchange) | 当 玩家的 快捷栏 发生改变 |
| 30 | [TriggerEvent.PlayerShortcutAddItem](#triggerevent-playershortcutadditem) | 当 玩家的 快捷栏 放入道具 |
| 31 | [TriggerEvent.PlayerShortcutRemItem](#triggerevent-playershortcutremitem) | 当 玩家的 快捷栏 取出道具 |
| 32 | [TriggerEvent.PlayerBackPackChange](#triggerevent-playerbackpackchange) | 当 玩家的 背包栏 发生改变 |
| 33 | [TriggerEvent.PlayerBackPackAddItem](#triggerevent-playerbackpackadditem) | 当 玩家的 背包栏 放入道具 |
| 34 | [TriggerEvent.PlayerBackPackRemItem](#triggerevent-playerbackpackremitem) | 当 玩家的 背包栏 取出道具 |
| 35 | [TriggerEvent.PlayerEquipChange](#triggerevent-playerequipchange) | 当 玩家的 装备栏 发生改变 |
| 36 | [TriggerEvent.PlayerEquipAddItem](#triggerevent-playerequipadditem) | 当 玩家的 装备栏 放入道具 |
| 37 | [TriggerEvent.PlayerEquipRemItem](#triggerevent-playerequipremitem) | 当 玩家的 装备栏 取出道具 |
| 38 | [TriggerEvent.PlayerEquipOn](#triggerevent-playerequipon) | 当 玩家 穿上 装备 |
| 39 | [TriggerEvent.PlayerEquipOff](#triggerevent-playerequipoff) | 当 玩家 脱下 装备 |
| 40 | [TriggerEvent.PlayerOpenInnerView](#triggerevent-playeropeninnerview) | 当 任意玩家 打开 游戏 内部页面 界面 |
| 41 | [TriggerEvent.PlayerCloseInnerView](#triggerevent-playercloseinnerview) | 当 任意玩家 关闭 游戏 内部页面 界面 |
| 42 | [TriggerEvent.PlayerUseBullet](#triggerevent-playerusebullet) | 当玩家持枪单次开火时 |

<a id="triggerevent-playerrevive"></a>
### triggerevent-playerrevive

- 事件描述： 玩家复活
- 事件名： **TriggerEvent.PlayerRevive**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playermoveoneblocksize"></a>
### triggerevent-playermoveoneblocksize

- 事件描述： 玩家移动
- 事件名： **TriggerEvent.PlayerMoveOneBlockSize**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerselectshortcut"></a>
### triggerevent-playerselectshortcut

- 事件描述： 玩家选中快捷栏
- 事件名： **TriggerEvent.PlayerSelectShortcut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerinvatefriend"></a>
### triggerevent-playerinvatefriend

- 事件描述： 玩家邀请好友
- 事件名： **TriggerEvent.PlayerInvateFriend**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x,y,z | 事件中的位置 |
  | toobjid | 事件中的目标对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-gameanyplayerentergame"></a>
### triggerevent-gameanyplayerentergame

- 事件描述： 当 玩家 进入游戏
- 事件名： **TriggerEvent.GameAnyPlayerEnterGame**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-gameanyplayerleavegame"></a>
### triggerevent-gameanyplayerleavegame

- 事件描述： 当 玩家 离开游戏
- 事件名： **TriggerEvent.GameAnyPlayerLeaveGame**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="triggerevent-gameanyplayervictory"></a>
### triggerevent-gameanyplayervictory

- 事件描述： 当 玩家 游戏胜利
- 事件名： **TriggerEvent.GameAnyPlayerVictory**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-gameanyplayerdefeat"></a>
### triggerevent-gameanyplayerdefeat

- 事件描述： 当 玩家 游戏失败
- 事件名： **TriggerEvent.GameAnyPlayerDefeat**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerclickblock"></a>
### triggerevent-playerclickblock

- 事件描述： 当 玩家 点击任意方块
- 事件名： **TriggerEvent.PlayerClickBlock**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="triggerevent-playerclickplayer"></a>
### triggerevent-playerclickplayer

- 事件描述： 当 玩家 点击任意玩家
- 事件名： **TriggerEvent.PlayerClickPlayer**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerclickmob"></a>
### triggerevent-playerclickmob

- 事件描述： 当 玩家 点击任意生物
- 事件名： **TriggerEvent.PlayerClickMob**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerclickprojectile"></a>
### triggerevent-playerclickprojectile

- 事件描述： 当 玩家 点击任意投掷物
- 事件名： **TriggerEvent.PlayerClickProjectile**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerclickdropitem"></a>
### triggerevent-playerclickdropitem

- 事件描述： 当 玩家 点击任意掉落物
- 事件名： **TriggerEvent.PlayerClickDropItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerclickentity"></a>
### triggerevent-playerclickentity

- 事件描述： 当 玩家 点击任意实体
- 事件名： **TriggerEvent.PlayerClickEntity**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerinputkeyclick"></a>
### triggerevent-playerinputkeyclick

- 事件描述： 当 任意玩家 点击 按键
- 事件名： **TriggerEvent.PlayerInputKeyClick**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | screenx | 屏幕坐标X |
  | screeny | 屏幕坐标Y |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerinputkeydown"></a>
### triggerevent-playerinputkeydown

- 事件描述： 当 任意玩家 按下 按键
- 事件名： **TriggerEvent.PlayerInputKeyDown**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | screenx | 屏幕坐标X |
  | screeny | 屏幕坐标Y |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerinputkeyup"></a>
### triggerevent-playerinputkeyup

- 事件描述： 当 任意玩家 抬起 按键
- 事件名： **TriggerEvent.PlayerInputKeyUp**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | screenx | 屏幕坐标X |
  | screeny | 屏幕坐标Y |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerinputkeyonpress"></a>
### triggerevent-playerinputkeyonpress

- 事件描述： 当 任意玩家 长按 按键
- 事件名： **TriggerEvent.PlayerInputKeyOnPress**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | screenx | 屏幕坐标X |
  | screeny | 屏幕坐标Y |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playernewinputcontent"></a>
### triggerevent-playernewinputcontent

- 事件描述： 玩家发送聊天信息
- 事件名： **TriggerEvent.PlayerNewInputContent**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | content | 事件中的字符串 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playergunaction"></a>
### triggerevent-playergunaction

- 事件描述： 当玩家持枪状态改变时
- 事件名： **TriggerEvent.PlayerGunAction**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | gunAction | 枪械动作 |
  | gunState | 枪械状态 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playermotionstatechange"></a>
### triggerevent-playermotionstatechange

- 事件描述： 当 玩家进入运动状态
- 事件名： **TriggerEvent.PlayerMotionStateChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | playermotion | 玩家行为动作 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playermotionstatechangeend"></a>
### triggerevent-playermotionstatechangeend

- 事件描述： 当 玩家离开运动状态
- 事件名： **TriggerEvent.PlayerMotionStateChangeEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | playermotion | 玩家行为动作 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playeradditem"></a>
### triggerevent-playeradditem

- 事件描述： 当 玩家 获得道具
- 事件名： **TriggerEvent.PlayerAddItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playeruseitem"></a>
### triggerevent-playeruseitem

- 事件描述： 当 玩家 开始使用道具
- 事件名： **TriggerEvent.PlayerUseItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerchargeitembegin"></a>
### triggerevent-playerchargeitembegin

- 事件描述： 当 玩家 开始蓄力道具
- 事件名： **TriggerEvent.PlayerChargeItemBegin**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerconsumeitem"></a>
### triggerevent-playerconsumeitem

- 事件描述： 当 玩家 消耗道具
- 事件名： **TriggerEvent.PlayerConsumeItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerpickupitem"></a>
### triggerevent-playerpickupitem

- 事件描述： 当 玩家 拾取道具
- 事件名： **TriggerEvent.PlayerPickUpItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerdiscarditem"></a>
### triggerevent-playerdiscarditem

- 事件描述： 当 玩家 丢弃道具
- 事件名： **TriggerEvent.PlayerDiscardItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerchargeitemend"></a>
### triggerevent-playerchargeitemend

- 事件描述： 当 玩家 结束蓄力道具
- 事件名： **TriggerEvent.PlayerChargeItemEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playershortcutchange"></a>
### triggerevent-playershortcutchange

- 事件描述： 当 玩家的 快捷栏 发生改变
- 事件名： **TriggerEvent.PlayerShortcutChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playershortcutadditem"></a>
### triggerevent-playershortcutadditem

- 事件描述： 当 玩家的 快捷栏 放入道具
- 事件名： **TriggerEvent.PlayerShortcutAddItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | vkey | 事件中的按键 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playershortcutremitem"></a>
### triggerevent-playershortcutremitem

- 事件描述： 当 玩家的 快捷栏 取出道具
- 事件名： **TriggerEvent.PlayerShortcutRemItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | vkey | 事件中的按键 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerbackpackchange"></a>
### triggerevent-playerbackpackchange

- 事件描述： 当 玩家的 背包栏 发生改变
- 事件名： **TriggerEvent.PlayerBackPackChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerbackpackadditem"></a>
### triggerevent-playerbackpackadditem

- 事件描述： 当 玩家的 背包栏 放入道具
- 事件名： **TriggerEvent.PlayerBackPackAddItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | vkey | 事件中的按键 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerbackpackremitem"></a>
### triggerevent-playerbackpackremitem

- 事件描述： 当 玩家的 背包栏 取出道具
- 事件名： **TriggerEvent.PlayerBackPackRemItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | vkey | 事件中的按键 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerequipchange"></a>
### triggerevent-playerequipchange

- 事件描述： 当 玩家的 装备栏 发生改变
- 事件名： **TriggerEvent.PlayerEquipChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerequipadditem"></a>
### triggerevent-playerequipadditem

- 事件描述： 当 玩家的 装备栏 放入道具
- 事件名： **TriggerEvent.PlayerEquipAddItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | vkey | 事件中的按键 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerequipremitem"></a>
### triggerevent-playerequipremitem

- 事件描述： 当 玩家的 装备栏 取出道具
- 事件名： **TriggerEvent.PlayerEquipRemItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | vkey | 事件中的按键 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerequipon"></a>
### triggerevent-playerequipon

- 事件描述： 当 玩家 穿上 装备
- 事件名： **TriggerEvent.PlayerEquipOn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerequipoff"></a>
### triggerevent-playerequipoff

- 事件描述： 当 玩家 脱下 装备
- 事件名： **TriggerEvent.PlayerEquipOff**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemix | 事件中的格子ID |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playeropeninnerview"></a>
### triggerevent-playeropeninnerview

- 事件描述： 当 任意玩家 打开 游戏 内部页面 界面
- 事件名： **TriggerEvent.PlayerOpenInnerView**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | eventobjid | 触发事件的对象 |
  | x,y,z | 事件中的位置 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playercloseinnerview"></a>
### triggerevent-playercloseinnerview

- 事件描述： 当 任意玩家 关闭 游戏 内部页面 界面
- 事件名： **TriggerEvent.PlayerCloseInnerView**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | eventobjid | 触发事件的对象 |
  | x,y,z | 事件中的位置 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerusebullet"></a>
### triggerevent-playerusebullet

- 事件描述： 当玩家持枪单次开火时
- 事件名： **TriggerEvent.PlayerUseBullet**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x,y,z | 事件中的位置 |
  | eventworldid | 事件中的星球 |
  | itemnum | 事件中的道具数量 |

<a id="方块"></a>
## 方块

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.BlockAdd](#triggerevent-blockadd) | 方块被创建 |
| 1 | [TriggerEvent.BlockRemove](#triggerevent-blockremove) | 当 方块 被被破坏 |
| 2 | [TriggerEvent.BlockDigBegin](#triggerevent-blockdigbegin) | 当 方块 被被挖掘 |
| 3 | [TriggerEvent.BlockDigEnd](#triggerevent-blockdigend) | 当 方块 被被挖掘完毕 |
| 4 | [TriggerEvent.BlockDigCancel](#triggerevent-blockdigcancel) | 当 方块 被被挖掘中断 |
| 5 | [TriggerEvent.BlockTrigger](#triggerevent-blocktrigger) | 当 方块 开关状态 发生改变 |
| 6 | [TriggerEvent.BlockChangeColor](#triggerevent-blockchangecolor) | 当 方块 颜色 发生改变 |
| 7 | [TriggerEvent.BlockChangeDir](#triggerevent-blockchangedir) | 当 方块 方向 发生改变 |
| 8 | [TriggerEvent.BlockContainerChange](#triggerevent-blockcontainerchange) | 当 储存容器 内 发生改变 |
| 9 | [TriggerEvent.BlockContainerPutIn](#triggerevent-blockcontainerputin) | 当 储存容器 内 放入道具 |
| 10 | [TriggerEvent.BlockContainerTakeOut](#triggerevent-blockcontainertakeout) | 当 储存容器 内 取出道具 |

<a id="triggerevent-blockadd"></a>
### triggerevent-blockadd

- 事件描述： 方块被创建
- 事件名： **TriggerEvent.BlockAdd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | defaultvalue | 自定义数值数据 |

<a id="triggerevent-blockremove"></a>
### triggerevent-blockremove

- 事件描述： 当 方块 被被破坏
- 事件名： **TriggerEvent.BlockRemove**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | defaultvalue | 自定义数值数据 |

<a id="triggerevent-blockdigbegin"></a>
### triggerevent-blockdigbegin

- 事件描述： 当 方块 被被挖掘
- 事件名： **TriggerEvent.BlockDigBegin**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 触发事件的生物类型 |

<a id="triggerevent-blockdigend"></a>
### triggerevent-blockdigend

- 事件描述： 当 方块 被被挖掘完毕
- 事件名： **TriggerEvent.BlockDigEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 触发事件的生物类型 |

<a id="triggerevent-blockdigcancel"></a>
### triggerevent-blockdigcancel

- 事件描述： 当 方块 被被挖掘中断
- 事件名： **TriggerEvent.BlockDigCancel**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 触发事件的生物类型 |

<a id="triggerevent-blocktrigger"></a>
### triggerevent-blocktrigger

- 事件描述： 当 方块 开关状态 发生改变
- 事件名： **TriggerEvent.BlockTrigger**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="triggerevent-blockchangecolor"></a>
### triggerevent-blockchangecolor

- 事件描述： 当 方块 颜色 发生改变
- 事件名： **TriggerEvent.BlockChangeColor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="triggerevent-blockchangedir"></a>
### triggerevent-blockchangedir

- 事件描述： 当 方块 方向 发生改变
- 事件名： **TriggerEvent.BlockChangeDir**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="triggerevent-blockcontainerchange"></a>
### triggerevent-blockcontainerchange

- 事件描述： 当 储存容器 内 发生改变
- 事件名： **TriggerEvent.BlockContainerChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventworldid | 事件中的星球 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="triggerevent-blockcontainerputin"></a>
### triggerevent-blockcontainerputin

- 事件描述： 当 储存容器 内 放入道具
- 事件名： **TriggerEvent.BlockContainerPutIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-blockcontainertakeout"></a>
### triggerevent-blockcontainertakeout

- 事件描述： 当 储存容器 内 取出道具
- 事件名： **TriggerEvent.BlockContainerTakeOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="界面"></a>
## 界面

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.UILostFocus](#triggerevent-uilostfocus) | 玩家在界面输入字符串 |
| 1 | [TriggerEvent.UISpineComplete](#triggerevent-uispinecomplete) | 当前界面的 元件 动画装载器播放完毕 |
| 2 | [TriggerEvent.UIShow](#triggerevent-uishow) | 当前界面被打开 |
| 3 | [TriggerEvent.UIHide](#triggerevent-uihide) | 当前界面被关闭 |
| 4 | [TriggerEvent.UIButtonClick](#triggerevent-uibuttonclick) | 当前界面的元件被点击 |
| 5 | [TriggerEvent.UIButtonTouchBegin](#triggerevent-uibuttontouchbegin) | 当前界面的元件被按下 |
| 6 | [TriggerEvent.UIButtonTouchEnd](#triggerevent-uibuttontouchend) | 当前界面的元件被抬起 |
| 7 | [TriggerEvent.UIButtonLongPress](#triggerevent-uibuttonlongpress) | 当前界面的元件被长按 |
| 8 | [TriggerEvent.UIGLoader3DTouchClick](#triggerevent-uigloader3dtouchclick) | 当前界面的元件被点击 |
| 9 | [TriggerEvent.UIGLoader3DTouchBegin](#triggerevent-uigloader3dtouchbegin) | 当前界面的元件被按下 |
| 10 | [TriggerEvent.UIGLoader3DTouchEnd](#triggerevent-uigloader3dtouchend) | 当前界面的元件被抬起 |
| 11 | [TriggerEvent.UIGLoader3DLongPress](#triggerevent-uigloader3dlongpress) | 当前界面的元件被长按 |
| 12 | [TriggerEvent.UIScrollPaneTouchBegin](#triggerevent-uiscrollpanetouchbegin) | 当前界面的触摸滑动开始%2 |
| 13 | [TriggerEvent.UIScrollPaneTouchEnd](#triggerevent-uiscrollpanetouchend) | 当前界面的触摸滑动结束%2 |
| 14 | [TriggerEvent.UIScrollPaneScrollEnd](#triggerevent-uiscrollpanescrollend) | 当前界面的惯性滑动结束%2 |

<a id="triggerevent-uilostfocus"></a>
### triggerevent-uilostfocus

- 事件描述： 玩家在界面输入字符串
- 事件名： **TriggerEvent.UILostFocus**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uispinecomplete"></a>
### triggerevent-uispinecomplete

- 事件描述： 当前界面的 元件 动画装载器播放完毕
- 事件名： **TriggerEvent.UISpineComplete**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uishow"></a>
### triggerevent-uishow

- 事件描述： 当前界面被打开
- 事件名： **TriggerEvent.UIShow**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uihide"></a>
### triggerevent-uihide

- 事件描述： 当前界面被关闭
- 事件名： **TriggerEvent.UIHide**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uibuttonclick"></a>
### triggerevent-uibuttonclick

- 事件描述： 当前界面的元件被点击
- 事件名： **TriggerEvent.UIButtonClick**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uibuttontouchbegin"></a>
### triggerevent-uibuttontouchbegin

- 事件描述： 当前界面的元件被按下
- 事件名： **TriggerEvent.UIButtonTouchBegin**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uibuttontouchend"></a>
### triggerevent-uibuttontouchend

- 事件描述： 当前界面的元件被抬起
- 事件名： **TriggerEvent.UIButtonTouchEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uibuttonlongpress"></a>
### triggerevent-uibuttonlongpress

- 事件描述： 当前界面的元件被长按
- 事件名： **TriggerEvent.UIButtonLongPress**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uigloader3dtouchclick"></a>
### triggerevent-uigloader3dtouchclick

- 事件描述： 当前界面的元件被点击
- 事件名： **TriggerEvent.UIGLoader3DTouchClick**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uigloader3dtouchbegin"></a>
### triggerevent-uigloader3dtouchbegin

- 事件描述： 当前界面的元件被按下
- 事件名： **TriggerEvent.UIGLoader3DTouchBegin**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uigloader3dtouchend"></a>
### triggerevent-uigloader3dtouchend

- 事件描述： 当前界面的元件被抬起
- 事件名： **TriggerEvent.UIGLoader3DTouchEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uigloader3dlongpress"></a>
### triggerevent-uigloader3dlongpress

- 事件描述： 当前界面的元件被长按
- 事件名： **TriggerEvent.UIGLoader3DLongPress**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uiscrollpanetouchbegin"></a>
### triggerevent-uiscrollpanetouchbegin

- 事件描述： 当前界面的触摸滑动开始%2
- 事件名： **TriggerEvent.UIScrollPaneTouchBegin**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uiscrollpanetouchend"></a>
### triggerevent-uiscrollpanetouchend

- 事件描述： 当前界面的触摸滑动结束%2
- 事件名： **TriggerEvent.UIScrollPaneTouchEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-uiscrollpanescrollend"></a>
### triggerevent-uiscrollpanescrollend

- 事件描述： 当前界面的惯性滑动结束%2
- 事件名： **TriggerEvent.UIScrollPaneScrollEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | CustomUI | 事件中的界面 |
  | content | 事件中的字符串 |
  | customdata | 自定义字符串数据 |
  | uielement | 事件中的元件 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="特效"></a>
## 特效

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.ParticlePosOnCreate](#triggerevent-particleposoncreate) | 当 特效 创建在任意位置 |
| 1 | [TriggerEvent.ParticleObjectOnCreate](#triggerevent-particleobjectoncreate) | 当 特效 创建在任意对象 |
| 2 | [TriggerEvent.ParticlePlayerOnCreate](#triggerevent-particleplayeroncreate) | 当 特效 创建在任意玩家 |
| 3 | [TriggerEvent.ParticleMobOnCreate](#triggerevent-particlemoboncreate) | 当 特效 创建在任意生物 |
| 4 | [TriggerEvent.ParticleProjectileOnCreate](#triggerevent-particleprojectileoncreate) | 当 特效 创建在任意投掷物 |
| 5 | [TriggerEvent.ParticleItemOnCreate](#triggerevent-particleitemoncreate) | 当 特效 创建在任意掉落物 |
| 6 | [TriggerEvent.ParticleEntityOnCreate](#triggerevent-particleentityoncreate) | 当 特效 创建在任意实体 |

<a id="triggerevent-particleposoncreate"></a>
### triggerevent-particleposoncreate

- 事件描述： 当 特效 创建在任意位置
- 事件名： **TriggerEvent.ParticlePosOnCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | effectid | 事件中的特效 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-particleobjectoncreate"></a>
### triggerevent-particleobjectoncreate

- 事件描述： 当 特效 创建在任意对象
- 事件名： **TriggerEvent.ParticleObjectOnCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | effectid | 事件中的特效 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-particleplayeroncreate"></a>
### triggerevent-particleplayeroncreate

- 事件描述： 当 特效 创建在任意玩家
- 事件名： **TriggerEvent.ParticlePlayerOnCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | effectid | 事件中的特效 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-particlemoboncreate"></a>
### triggerevent-particlemoboncreate

- 事件描述： 当 特效 创建在任意生物
- 事件名： **TriggerEvent.ParticleMobOnCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | effectid | 事件中的特效 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-particleprojectileoncreate"></a>
### triggerevent-particleprojectileoncreate

- 事件描述： 当 特效 创建在任意投掷物
- 事件名： **TriggerEvent.ParticleProjectileOnCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | effectid | 事件中的特效 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-particleitemoncreate"></a>
### triggerevent-particleitemoncreate

- 事件描述： 当 特效 创建在任意掉落物
- 事件名： **TriggerEvent.ParticleItemOnCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | effectid | 事件中的特效 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-particleentityoncreate"></a>
### triggerevent-particleentityoncreate

- 事件描述： 当 特效 创建在任意实体
- 事件名： **TriggerEvent.ParticleEntityOnCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | effectid | 事件中的特效 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="开发者"></a>
## 开发者

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.DeveloperBuyItem](#triggerevent-developerbuyitem) | 任意玩家购买或提取开发者商店道具 |

<a id="triggerevent-developerbuyitem"></a>
### triggerevent-developerbuyitem

- 事件描述： 任意玩家购买或提取开发者商店道具
- 事件名： **TriggerEvent.DeveloperBuyItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | itemid | 事件中的道具类型 |
  | eventobjid | 触发事件的对象 |
  | x,y,z | 事件中的位置 |
  | eventworldid | 事件中的星球 |

<a id="对象"></a>
## 对象

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.PlayerCollideToPlayer](#triggerevent-playercollidetoplayer) | 当 任意玩家和任意玩家 碰撞开始 |
| 1 | [TriggerEvent.PlayerCollideToMob](#triggerevent-playercollidetomob) | 当 任意玩家和任意生物 碰撞开始 |
| 2 | [TriggerEvent.PlayerCollideToMissile](#triggerevent-playercollidetomissile) | 当 任意玩家和任意投掷物 碰撞开始 |
| 3 | [TriggerEvent.PlayerCollideToDropItem](#triggerevent-playercollidetodropitem) | 当 任意玩家和任意掉落物 碰撞开始 |
| 4 | [TriggerEvent.PlayerCollideToEntity](#triggerevent-playercollidetoentity) | 当 任意玩家和任意实体 碰撞开始 |
| 5 | [TriggerEvent.PlayerCollideToAreaObj](#triggerevent-playercollidetoareaobj) | 当 任意玩家和任意区域 碰撞开始 |
| 6 | [TriggerEvent.MobCollideToPlayer](#triggerevent-mobcollidetoplayer) | 当 任意生物和任意玩家 碰撞开始 |
| 7 | [TriggerEvent.MobCollideToMob](#triggerevent-mobcollidetomob) | 当 任意生物和任意生物 碰撞开始 |
| 8 | [TriggerEvent.MobCollideToMissile](#triggerevent-mobcollidetomissile) | 当 任意生物和任意投掷物 碰撞开始 |
| 9 | [TriggerEvent.MobCollideToDropItem](#triggerevent-mobcollidetodropitem) | 当 任意生物和任意掉落物 碰撞开始 |
| 10 | [TriggerEvent.MobCollideToEntity](#triggerevent-mobcollidetoentity) | 当 任意生物和任意实体 碰撞开始 |
| 11 | [TriggerEvent.MobCollideToAreaObj](#triggerevent-mobcollidetoareaobj) | 当 任意生物和任意区域 碰撞开始 |
| 12 | [TriggerEvent.MissileCollideToPlayer](#triggerevent-missilecollidetoplayer) | 当 任意投掷物和任意玩家 碰撞开始 |
| 13 | [TriggerEvent.MissileCollideToMob](#triggerevent-missilecollidetomob) | 当 任意投掷物和任意生物 碰撞开始 |
| 14 | [TriggerEvent.MissileCollideToMissile](#triggerevent-missilecollidetomissile) | 当 任意投掷物和任意投掷物 碰撞开始 |
| 15 | [TriggerEvent.MissileCollideToDropItem](#triggerevent-missilecollidetodropitem) | 当 任意投掷物和任意掉落物 碰撞开始 |
| 16 | [TriggerEvent.MissileCollideToEntity](#triggerevent-missilecollidetoentity) | 当 任意投掷物和任意实体 碰撞开始 |
| 17 | [TriggerEvent.MissileCollideToAreaObj](#triggerevent-missilecollidetoareaobj) | 当 任意投掷物和任意区域 碰撞开始 |
| 18 | [TriggerEvent.DropItemCollideToPlayer](#triggerevent-dropitemcollidetoplayer) | 当 任意掉落物和任意玩家 碰撞开始 |
| 19 | [TriggerEvent.DropItemCollideToMob](#triggerevent-dropitemcollidetomob) | 当 任意掉落物和任意生物 碰撞开始 |
| 20 | [TriggerEvent.DropItemCollideToMissile](#triggerevent-dropitemcollidetomissile) | 当 任意掉落物和任意投掷物 碰撞开始 |
| 21 | [TriggerEvent.DropItemCollideToDropItem](#triggerevent-dropitemcollidetodropitem) | 当 任意掉落物和任意掉落物 碰撞开始 |
| 22 | [TriggerEvent.DropItemCollideToEntity](#triggerevent-dropitemcollidetoentity) | 当 任意掉落物和任意实体 碰撞开始 |
| 23 | [TriggerEvent.DropItemCollideToAreaObj](#triggerevent-dropitemcollidetoareaobj) | 当 任意掉落物和任意区域 碰撞开始 |
| 24 | [TriggerEvent.EntityCollideToPlayer](#triggerevent-entitycollidetoplayer) | 当 任意实体和任意玩家 碰撞开始 |
| 25 | [TriggerEvent.EntityCollideToMob](#triggerevent-entitycollidetomob) | 当 任意实体和任意生物 碰撞开始 |
| 26 | [TriggerEvent.EntityCollideToMissile](#triggerevent-entitycollidetomissile) | 当 任意实体和任意投掷物 碰撞开始 |
| 27 | [TriggerEvent.EntityCollideToDropItem](#triggerevent-entitycollidetodropitem) | 当 任意实体和任意掉落物 碰撞开始 |
| 28 | [TriggerEvent.EntityCollideToEntity](#triggerevent-entitycollidetoentity) | 当 任意实体和任意实体 碰撞开始 |
| 29 | [TriggerEvent.EntityCollideToAreaObj](#triggerevent-entitycollidetoareaobj) | 当 任意实体和任意区域 碰撞开始 |
| 30 | [TriggerEvent.AreaObjCollideToPlayer](#triggerevent-areaobjcollidetoplayer) | 当 任意区域和任意玩家 碰撞开始 |
| 31 | [TriggerEvent.AreaObjCollideToMob](#triggerevent-areaobjcollidetomob) | 当 任意区域和任意生物 碰撞开始 |
| 32 | [TriggerEvent.AreaObjCollideToMissile](#triggerevent-areaobjcollidetomissile) | 当 任意区域和任意投掷物 碰撞开始 |
| 33 | [TriggerEvent.AreaObjCollideToDropItem](#triggerevent-areaobjcollidetodropitem) | 当 任意区域和任意掉落物 碰撞开始 |
| 34 | [TriggerEvent.AreaObjCollideToEntity](#triggerevent-areaobjcollidetoentity) | 当 任意区域和任意实体 碰撞开始 |
| 35 | [TriggerEvent.AreaObjCollideToAreaObj](#triggerevent-areaobjcollidetoareaobj) | 当 任意区域和任意区域 碰撞开始 |
| 36 | [TriggerEvent.PlayerAreaIn](#triggerevent-playerareain) | 当 任意玩家 进入 区域 |
| 37 | [TriggerEvent.PlayerAreaOut](#triggerevent-playerareaout) | 当 任意玩家 离开 区域 |
| 38 | [TriggerEvent.MobAreaIn](#triggerevent-mobareain) | 当 任意生物 进入 区域 |
| 39 | [TriggerEvent.MobAreaOut](#triggerevent-mobareaout) | 当 任意生物 离开 区域 |
| 40 | [TriggerEvent.MissileAreaIn](#triggerevent-missileareain) | 当 任意投掷物 进入 区域 |
| 41 | [TriggerEvent.MissileAreaOut](#triggerevent-missileareaout) | 当 任意投掷物 离开 区域 |
| 42 | [TriggerEvent.DropItemAreaIn](#triggerevent-dropitemareain) | 当 任意掉落物 进入 区域 |
| 43 | [TriggerEvent.DropItemAreaOut](#triggerevent-dropitemareaout) | 当 任意掉落物 离开 区域 |
| 44 | [TriggerEvent.EntityAreaIn](#triggerevent-entityareain) | 当 任意实体 进入 区域 |
| 45 | [TriggerEvent.EntityAreaOut](#triggerevent-entityareaout) | 当 任意实体 离开 区域 |
| 46 | [TriggerEvent.AreaObjAreaIn](#triggerevent-areaobjareain) | 当 任意区域 进入 区域 |
| 47 | [TriggerEvent.AreaObjAreaOut](#triggerevent-areaobjareaout) | 当 任意区域 离开 区域 |
| 48 | [TriggerEvent.MobCreate](#triggerevent-mobcreate) | 当 任意生物 被创建 |
| 49 | [TriggerEvent.EntityCreate](#triggerevent-entitycreate) | 当 任意实体 被创建 |
| 50 | [TriggerEvent.AreaObjCreate](#triggerevent-areaobjcreate) | 当 任意区域 被创建 |

<a id="triggerevent-playercollidetoplayer"></a>
### triggerevent-playercollidetoplayer

- 事件描述： 当 任意玩家和任意玩家 碰撞开始
- 事件名： **TriggerEvent.PlayerCollideToPlayer**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playercollidetomob"></a>
### triggerevent-playercollidetomob

- 事件描述： 当 任意玩家和任意生物 碰撞开始
- 事件名： **TriggerEvent.PlayerCollideToMob**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playercollidetomissile"></a>
### triggerevent-playercollidetomissile

- 事件描述： 当 任意玩家和任意投掷物 碰撞开始
- 事件名： **TriggerEvent.PlayerCollideToMissile**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playercollidetodropitem"></a>
### triggerevent-playercollidetodropitem

- 事件描述： 当 任意玩家和任意掉落物 碰撞开始
- 事件名： **TriggerEvent.PlayerCollideToDropItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playercollidetoentity"></a>
### triggerevent-playercollidetoentity

- 事件描述： 当 任意玩家和任意实体 碰撞开始
- 事件名： **TriggerEvent.PlayerCollideToEntity**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playercollidetoareaobj"></a>
### triggerevent-playercollidetoareaobj

- 事件描述： 当 任意玩家和任意区域 碰撞开始
- 事件名： **TriggerEvent.PlayerCollideToAreaObj**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobcollidetoplayer"></a>
### triggerevent-mobcollidetoplayer

- 事件描述： 当 任意生物和任意玩家 碰撞开始
- 事件名： **TriggerEvent.MobCollideToPlayer**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobcollidetomob"></a>
### triggerevent-mobcollidetomob

- 事件描述： 当 任意生物和任意生物 碰撞开始
- 事件名： **TriggerEvent.MobCollideToMob**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobcollidetomissile"></a>
### triggerevent-mobcollidetomissile

- 事件描述： 当 任意生物和任意投掷物 碰撞开始
- 事件名： **TriggerEvent.MobCollideToMissile**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobcollidetodropitem"></a>
### triggerevent-mobcollidetodropitem

- 事件描述： 当 任意生物和任意掉落物 碰撞开始
- 事件名： **TriggerEvent.MobCollideToDropItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobcollidetoentity"></a>
### triggerevent-mobcollidetoentity

- 事件描述： 当 任意生物和任意实体 碰撞开始
- 事件名： **TriggerEvent.MobCollideToEntity**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobcollidetoareaobj"></a>
### triggerevent-mobcollidetoareaobj

- 事件描述： 当 任意生物和任意区域 碰撞开始
- 事件名： **TriggerEvent.MobCollideToAreaObj**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missilecollidetoplayer"></a>
### triggerevent-missilecollidetoplayer

- 事件描述： 当 任意投掷物和任意玩家 碰撞开始
- 事件名： **TriggerEvent.MissileCollideToPlayer**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missilecollidetomob"></a>
### triggerevent-missilecollidetomob

- 事件描述： 当 任意投掷物和任意生物 碰撞开始
- 事件名： **TriggerEvent.MissileCollideToMob**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missilecollidetomissile"></a>
### triggerevent-missilecollidetomissile

- 事件描述： 当 任意投掷物和任意投掷物 碰撞开始
- 事件名： **TriggerEvent.MissileCollideToMissile**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missilecollidetodropitem"></a>
### triggerevent-missilecollidetodropitem

- 事件描述： 当 任意投掷物和任意掉落物 碰撞开始
- 事件名： **TriggerEvent.MissileCollideToDropItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missilecollidetoentity"></a>
### triggerevent-missilecollidetoentity

- 事件描述： 当 任意投掷物和任意实体 碰撞开始
- 事件名： **TriggerEvent.MissileCollideToEntity**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missilecollidetoareaobj"></a>
### triggerevent-missilecollidetoareaobj

- 事件描述： 当 任意投掷物和任意区域 碰撞开始
- 事件名： **TriggerEvent.MissileCollideToAreaObj**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemcollidetoplayer"></a>
### triggerevent-dropitemcollidetoplayer

- 事件描述： 当 任意掉落物和任意玩家 碰撞开始
- 事件名： **TriggerEvent.DropItemCollideToPlayer**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemcollidetomob"></a>
### triggerevent-dropitemcollidetomob

- 事件描述： 当 任意掉落物和任意生物 碰撞开始
- 事件名： **TriggerEvent.DropItemCollideToMob**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemcollidetomissile"></a>
### triggerevent-dropitemcollidetomissile

- 事件描述： 当 任意掉落物和任意投掷物 碰撞开始
- 事件名： **TriggerEvent.DropItemCollideToMissile**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemcollidetodropitem"></a>
### triggerevent-dropitemcollidetodropitem

- 事件描述： 当 任意掉落物和任意掉落物 碰撞开始
- 事件名： **TriggerEvent.DropItemCollideToDropItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemcollidetoentity"></a>
### triggerevent-dropitemcollidetoentity

- 事件描述： 当 任意掉落物和任意实体 碰撞开始
- 事件名： **TriggerEvent.DropItemCollideToEntity**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemcollidetoareaobj"></a>
### triggerevent-dropitemcollidetoareaobj

- 事件描述： 当 任意掉落物和任意区域 碰撞开始
- 事件名： **TriggerEvent.DropItemCollideToAreaObj**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entitycollidetoplayer"></a>
### triggerevent-entitycollidetoplayer

- 事件描述： 当 任意实体和任意玩家 碰撞开始
- 事件名： **TriggerEvent.EntityCollideToPlayer**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entitycollidetomob"></a>
### triggerevent-entitycollidetomob

- 事件描述： 当 任意实体和任意生物 碰撞开始
- 事件名： **TriggerEvent.EntityCollideToMob**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entitycollidetomissile"></a>
### triggerevent-entitycollidetomissile

- 事件描述： 当 任意实体和任意投掷物 碰撞开始
- 事件名： **TriggerEvent.EntityCollideToMissile**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entitycollidetodropitem"></a>
### triggerevent-entitycollidetodropitem

- 事件描述： 当 任意实体和任意掉落物 碰撞开始
- 事件名： **TriggerEvent.EntityCollideToDropItem**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entitycollidetoentity"></a>
### triggerevent-entitycollidetoentity

- 事件描述： 当 任意实体和任意实体 碰撞开始
- 事件名： **TriggerEvent.EntityCollideToEntity**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entitycollidetoareaobj"></a>
### triggerevent-entitycollidetoareaobj

- 事件描述： 当 任意实体和任意区域 碰撞开始
- 事件名： **TriggerEvent.EntityCollideToAreaObj**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjcollidetoplayer"></a>
### triggerevent-areaobjcollidetoplayer

- 事件描述： 当 任意区域和任意玩家 碰撞开始
- 事件名： **TriggerEvent.AreaObjCollideToPlayer**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjcollidetomob"></a>
### triggerevent-areaobjcollidetomob

- 事件描述： 当 任意区域和任意生物 碰撞开始
- 事件名： **TriggerEvent.AreaObjCollideToMob**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjcollidetomissile"></a>
### triggerevent-areaobjcollidetomissile

- 事件描述： 当 任意区域和任意投掷物 碰撞开始
- 事件名： **TriggerEvent.AreaObjCollideToMissile**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjcollidetodropitem"></a>
### triggerevent-areaobjcollidetodropitem

- 事件描述： 当 任意区域和任意掉落物 碰撞开始
- 事件名： **TriggerEvent.AreaObjCollideToDropItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjcollidetoentity"></a>
### triggerevent-areaobjcollidetoentity

- 事件描述： 当 任意区域和任意实体 碰撞开始
- 事件名： **TriggerEvent.AreaObjCollideToEntity**
- 说明： 当前 C++ 碰撞派发会排除任一方为实体的情况，此事件不会触发。
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjcollidetoareaobj"></a>
### triggerevent-areaobjcollidetoareaobj

- 事件描述： 当 任意区域和任意区域 碰撞开始
- 事件名： **TriggerEvent.AreaObjCollideToAreaObj**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | EventObjType |   |
  | ToolObjType |   |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerareain"></a>
### triggerevent-playerareain

- 事件描述： 当 任意玩家 进入 区域
- 事件名： **TriggerEvent.PlayerAreaIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerareaout"></a>
### triggerevent-playerareaout

- 事件描述： 当 任意玩家 离开 区域
- 事件名： **TriggerEvent.PlayerAreaOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobareain"></a>
### triggerevent-mobareain

- 事件描述： 当 任意生物 进入 区域
- 事件名： **TriggerEvent.MobAreaIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobareaout"></a>
### triggerevent-mobareaout

- 事件描述： 当 任意生物 离开 区域
- 事件名： **TriggerEvent.MobAreaOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missileareain"></a>
### triggerevent-missileareain

- 事件描述： 当 任意投掷物 进入 区域
- 事件名： **TriggerEvent.MissileAreaIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-missileareaout"></a>
### triggerevent-missileareaout

- 事件描述： 当 任意投掷物 离开 区域
- 事件名： **TriggerEvent.MissileAreaOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemareain"></a>
### triggerevent-dropitemareain

- 事件描述： 当 任意掉落物 进入 区域
- 事件名： **TriggerEvent.DropItemAreaIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitemareaout"></a>
### triggerevent-dropitemareaout

- 事件描述： 当 任意掉落物 离开 区域
- 事件名： **TriggerEvent.DropItemAreaOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entityareain"></a>
### triggerevent-entityareain

- 事件描述： 当 任意实体 进入 区域
- 事件名： **TriggerEvent.EntityAreaIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entityareaout"></a>
### triggerevent-entityareaout

- 事件描述： 当 任意实体 离开 区域
- 事件名： **TriggerEvent.EntityAreaOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjareain"></a>
### triggerevent-areaobjareain

- 事件描述： 当 任意区域 进入 区域
- 事件名： **TriggerEvent.AreaObjAreaIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjareaout"></a>
### triggerevent-areaobjareaout

- 事件描述： 当 任意区域 离开 区域
- 事件名： **TriggerEvent.AreaObjAreaOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | areaid | 事件中的区域ID |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobcreate"></a>
### triggerevent-mobcreate

- 事件描述： 当 任意生物 被创建
- 事件名： **TriggerEvent.MobCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-entitycreate"></a>
### triggerevent-entitycreate

- 事件描述： 当 任意实体 被创建
- 事件名： **TriggerEvent.EntityCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-areaobjcreate"></a>
### triggerevent-areaobjcreate

- 事件描述： 当 任意区域 被创建
- 事件名： **TriggerEvent.AreaObjCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | actorid | 触发事件的生物类型 |
  | areaid | 事件中的区域ID |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="角色"></a>
## 角色

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.PlayerBeHurt](#triggerevent-playerbehurt) | 当 任意玩家 受到伤害 |
| 1 | [TriggerEvent.PlayerDie](#triggerevent-playerdie) | 当 任意玩家 被击败 |
| 2 | [TriggerEvent.MobBeHurt](#triggerevent-mobbehurt) | 当 任意生物 受到伤害 |
| 3 | [TriggerEvent.MobDie](#triggerevent-mobdie) | 当 任意生物 被击败 |
| 4 | [TriggerEvent.PlayerAttack](#triggerevent-playerattack) | 当 任意玩家 开始攻击 |
| 5 | [TriggerEvent.PlayerAttackHit](#triggerevent-playerattackhit) | 当 任意玩家 攻击命中 |
| 6 | [TriggerEvent.PlayerDefeatActor](#triggerevent-playerdefeatactor) | 当 任意玩家 击败目标 |
| 7 | [TriggerEvent.PlayerDamageActor](#triggerevent-playerdamageactor) | 当 任意玩家 造成伤害 |
| 8 | [TriggerEvent.MobAttack](#triggerevent-mobattack) | 当 任意生物 开始攻击 |
| 9 | [TriggerEvent.MobAttackHit](#triggerevent-mobattackhit) | 当 任意生物 攻击命中 |
| 10 | [TriggerEvent.MobBeat](#triggerevent-mobbeat) | 当 任意生物 击败目标 |
| 11 | [TriggerEvent.MobDamage](#triggerevent-mobdamage) | 当 任意生物 造成伤害 |
| 12 | [TriggerEvent.PlayerAddBuff](#triggerevent-playeraddbuff) | 当 任意玩家 获得 状态 |
| 13 | [TriggerEvent.PlayerRemoveBuff](#triggerevent-playerremovebuff) | 当 任意玩家 失去 状态 |
| 14 | [TriggerEvent.MobAddBuff](#triggerevent-mobaddbuff) | 当 任意生物 获得 状态 |
| 15 | [TriggerEvent.MobRemoveBuff](#triggerevent-mobremovebuff) | 当 任意生物 失去 状态 |
| 16 | [TriggerEvent.PlayerChangeAttr](#triggerevent-playerchangeattr) | 当 任意玩家 的属性改变 |
| 17 | [TriggerEvent.MobChangeAttr](#triggerevent-mobchangeattr) | 当 任意生物 的属性改变 |
| 18 | [TriggerEvent.ActorPickupActor](#triggerevent-actorpickupactor) | 当角色举起角色 |
| 19 | [TriggerEvent.PlayerModelChange](#triggerevent-playermodelchange) | 当 任意玩家 的主模型改变 |
| 20 | [TriggerEvent.MobModelChange](#triggerevent-mobmodelchange) | 当 任意生物 的主模型改变 |
| 21 | [TriggerEvent.PlayerAttrStateChange](#triggerevent-playerattrstatechange) | 当 任意玩家权限发生改变 |
| 22 | [TriggerEvent.MobAttrStateChange](#triggerevent-mobattrstatechange) | 当 任意生物权限发生改变 |
| 23 | [TriggerEvent.PlayerMountActor](#triggerevent-playermountactor) | 当任意玩家 骑乘坐骑/载具 |
| 24 | [TriggerEvent.MobMountActor](#triggerevent-mobmountactor) | 当任意生物 骑乘坐骑/载具 |
| 25 | [TriggerEvent.PlayerDismountActor](#triggerevent-playerdismountactor) | 当 任意玩家 取消骑乘 |
| 26 | [TriggerEvent.MobDismountActor](#triggerevent-mobdismountactor) | 当 任意生物 取消骑乘 |

<a id="triggerevent-playerbehurt"></a>
### triggerevent-playerbehurt

- 事件描述： 当 任意玩家 受到伤害
- 事件名： **TriggerEvent.PlayerBeHurt**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | hurtlv | 事件中的伤害值 |
  | toobjid | 事件中的目标对象 |
  | hurttype | 伤害类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerdie"></a>
### triggerevent-playerdie

- 事件描述： 当 任意玩家 被击败
- 事件名： **TriggerEvent.PlayerDie**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobbehurt"></a>
### triggerevent-mobbehurt

- 事件描述： 当 任意生物 受到伤害
- 事件名： **TriggerEvent.MobBeHurt**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | hurtlv | 事件中的伤害值 |
  | toobjid | 事件中的目标对象 |
  | hurttype | 伤害类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobdie"></a>
### triggerevent-mobdie

- 事件描述： 当 任意生物 被击败
- 事件名： **TriggerEvent.MobDie**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | helperobjid |   |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerattack"></a>
### triggerevent-playerattack

- 事件描述： 当 任意玩家 开始攻击
- 事件名： **TriggerEvent.PlayerAttack**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerattackhit"></a>
### triggerevent-playerattackhit

- 事件描述： 当 任意玩家 攻击命中
- 事件名： **TriggerEvent.PlayerAttackHit**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerdefeatactor"></a>
### triggerevent-playerdefeatactor

- 事件描述： 当 任意玩家 击败目标
- 事件名： **TriggerEvent.PlayerDefeatActor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerdamageactor"></a>
### triggerevent-playerdamageactor

- 事件描述： 当 任意玩家 造成伤害
- 事件名： **TriggerEvent.PlayerDamageActor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | hurtlv | 事件中的伤害值 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobattack"></a>
### triggerevent-mobattack

- 事件描述： 当 任意生物 开始攻击
- 事件名： **TriggerEvent.MobAttack**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobattackhit"></a>
### triggerevent-mobattackhit

- 事件描述： 当 任意生物 攻击命中
- 事件名： **TriggerEvent.MobAttackHit**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobbeat"></a>
### triggerevent-mobbeat

- 事件描述： 当 任意生物 击败目标
- 事件名： **TriggerEvent.MobBeat**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobdamage"></a>
### triggerevent-mobdamage

- 事件描述： 当 任意生物 造成伤害
- 事件名： **TriggerEvent.MobDamage**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | hurtlv | 事件中的伤害值 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playeraddbuff"></a>
### triggerevent-playeraddbuff

- 事件描述： 当 任意玩家 获得 状态
- 事件名： **TriggerEvent.PlayerAddBuff**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | buff |   |
  | buffid | 事件中的状态效果 |
  | bufflvl |   |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerremovebuff"></a>
### triggerevent-playerremovebuff

- 事件描述： 当 任意玩家 失去 状态
- 事件名： **TriggerEvent.PlayerRemoveBuff**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | buff |   |
  | buffid | 事件中的状态效果 |
  | bufflvl |   |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobaddbuff"></a>
### triggerevent-mobaddbuff

- 事件描述： 当 任意生物 获得 状态
- 事件名： **TriggerEvent.MobAddBuff**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | buff |   |
  | buffid | 事件中的状态效果 |
  | bufflvl |   |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobremovebuff"></a>
### triggerevent-mobremovebuff

- 事件描述： 当 任意生物 失去 状态
- 事件名： **TriggerEvent.MobRemoveBuff**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | buff |   |
  | buffid | 事件中的状态效果 |
  | bufflvl |   |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerchangeattr"></a>
### triggerevent-playerchangeattr

- 事件描述： 当 任意玩家 的属性改变
- 事件名： **TriggerEvent.PlayerChangeAttr**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 自定义数值数据 |
  | playerattr | 玩家属性 |
  | playerattrval | 玩家属性值 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobchangeattr"></a>
### triggerevent-mobchangeattr

- 事件描述： 当 任意生物 的属性改变
- 事件名： **TriggerEvent.MobChangeAttr**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | actorattr | 生物属性 |
  | actorattrval | 生物属性值 |
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-actorpickupactor"></a>
### triggerevent-actorpickupactor

- 事件描述： 当角色举起角色
- 事件名： **TriggerEvent.ActorPickupActor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | pickupType | 举起或放下类型 |
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playermodelchange"></a>
### triggerevent-playermodelchange

- 事件描述： 当 任意玩家 的主模型改变
- 事件名： **TriggerEvent.PlayerModelChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobmodelchange"></a>
### triggerevent-mobmodelchange

- 事件描述： 当 任意生物 的主模型改变
- 事件名： **TriggerEvent.MobModelChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerattrstatechange"></a>
### triggerevent-playerattrstatechange

- 事件描述： 当 任意玩家权限发生改变
- 事件名： **TriggerEvent.PlayerAttrStateChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | attstateType |   |
  | attstateValue |   |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobattrstatechange"></a>
### triggerevent-mobattrstatechange

- 事件描述： 当 任意生物权限发生改变
- 事件名： **TriggerEvent.MobAttrStateChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | attstateType |   |
  | attstateValue |   |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playermountactor"></a>
### triggerevent-playermountactor

- 事件描述： 当任意玩家 骑乘坐骑/载具
- 事件名： **TriggerEvent.PlayerMountActor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobmountactor"></a>
### triggerevent-mobmountactor

- 事件描述： 当任意生物 骑乘坐骑/载具
- 事件名： **TriggerEvent.MobMountActor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-playerdismountactor"></a>
### triggerevent-playerdismountactor

- 事件描述： 当 任意玩家 取消骑乘
- 事件名： **TriggerEvent.PlayerDismountActor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-mobdismountactor"></a>
### triggerevent-mobdismountactor

- 事件描述： 当 任意生物 取消骑乘
- 事件名： **TriggerEvent.MobDismountActor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | targetactorid | 事件中的目标生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="投掷物"></a>
## 投掷物

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.MissileCreate](#triggerevent-missilecreate) | 投掷物创建 |
| 1 | [TriggerEvent.ProjectileHitBlock](#triggerevent-projectilehitblock) | 当 投掷物 击中 任意方块 |
| 2 | [TriggerEvent.ProjectileHitPlayer](#triggerevent-projectilehitplayer) | 当 投掷物 击中 任意玩家 |
| 3 | [TriggerEvent.ProjectileHitMob](#triggerevent-projectilehitmob) | 当 投掷物 击中 任意生物 |
| 4 | [TriggerEvent.ProjectileHitProj](#triggerevent-projectilehitproj) | 当 投掷物 击中 任意投掷物 |
| 5 | [TriggerEvent.ProjectileHitItem](#triggerevent-projectilehititem) | 当 投掷物 击中 任意掉落物 |
| 6 | [TriggerEvent.ProjectileHitEntity](#triggerevent-projectilehitentity) | 当 投掷物 击中 任意实体 |

<a id="triggerevent-missilecreate"></a>
### triggerevent-missilecreate

- 事件描述： 投掷物创建
- 事件名： **TriggerEvent.MissileCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 触发事件的生物类型 |
  | eventobjid | 触发事件的对象 |
  | helperobjid |   |
  | toobjid | 事件中的目标对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-projectilehitblock"></a>
### triggerevent-projectilehitblock

- 事件描述： 当 投掷物 击中 任意方块
- 事件名： **TriggerEvent.ProjectileHitBlock**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | defaultvalue | 被命中对象类型（内部用于事件分流） |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventobjid | 被命中的对象 |
  | actorid | 发射投掷物的生物类型 |
  | helperobjid | 发射投掷物的对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-projectilehitplayer"></a>
### triggerevent-projectilehitplayer

- 事件描述： 当 投掷物 击中 任意玩家
- 事件名： **TriggerEvent.ProjectileHitPlayer**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 被命中对象类型（内部用于事件分流） |
  | eventobjid | 被命中的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 命中的投掷物对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 发射投掷物的生物类型 |
  | helperobjid | 发射投掷物的对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-projectilehitmob"></a>
### triggerevent-projectilehitmob

- 事件描述： 当 投掷物 击中 任意生物
- 事件名： **TriggerEvent.ProjectileHitMob**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 被命中对象类型（内部用于事件分流） |
  | eventobjid | 被命中的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 命中的投掷物对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | targetactorid | 事件中的目标生物类型 |
  | actorid | 发射投掷物的生物类型 |
  | helperobjid | 发射投掷物的对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-projectilehitproj"></a>
### triggerevent-projectilehitproj

- 事件描述： 当 投掷物 击中 任意投掷物
- 事件名： **TriggerEvent.ProjectileHitProj**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 被命中对象类型（内部用于事件分流） |
  | eventobjid | 被命中的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 命中的投掷物对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 发射投掷物的生物类型 |
  | helperobjid | 发射投掷物的对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-projectilehititem"></a>
### triggerevent-projectilehititem

- 事件描述： 当 投掷物 击中 任意掉落物
- 事件名： **TriggerEvent.ProjectileHitItem**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 被命中对象类型（内部用于事件分流） |
  | eventobjid | 被命中的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 命中的投掷物对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 发射投掷物的生物类型 |
  | helperobjid | 发射投掷物的对象 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-projectilehitentity"></a>
### triggerevent-projectilehitentity

- 事件描述： 当 投掷物 击中 任意实体
- 事件名： **TriggerEvent.ProjectileHitEntity**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 被命中对象类型（内部用于事件分流） |
  | eventobjid | 被命中的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 命中的投掷物对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | actorid | 发射投掷物的生物类型 |
  | helperobjid | 发射投掷物的对象 |
  | eventworldid | 事件中的星球 |

<a id="掉落物"></a>
## 掉落物

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [TriggerEvent.ItemCreate](#triggerevent-itemcreate) | 当掉落物创建 |
| 1 | [TriggerEvent.DropItemPickup](#triggerevent-dropitempickup) | 当 掉落物 被拾取 |
| 2 | [TriggerEvent.ItemDisappear](#triggerevent-itemdisappear) | 当 掉落物 消失 |

<a id="triggerevent-itemcreate"></a>
### triggerevent-itemcreate

- 事件描述： 当掉落物创建
- 事件名： **TriggerEvent.ItemCreate**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-dropitempickup"></a>
### triggerevent-dropitempickup

- 事件描述： 当 掉落物 被拾取
- 事件名： **TriggerEvent.DropItemPickup**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 拾取掉落物的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | toobjid | 被拾取的掉落物对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | blockid | 事件中的方块类型 |
  | actorid | 触发事件的生物类型 |
  | eventworldid | 事件中的星球 |

<a id="triggerevent-itemdisappear"></a>
### triggerevent-itemdisappear

- 事件描述： 当 掉落物 消失
- 事件名： **TriggerEvent.ItemDisappear**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | itemid | 事件中的道具类型 |
  | itemnum | 事件中的道具数量 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |
