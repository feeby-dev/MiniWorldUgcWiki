> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/apis/componentevent.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="组件事件管理"></a>
## 组件事件管理

**添加监听函数调用方式参考：[**`组件函数`**](../introduction/componentapi.md#addevent)**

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
> - self:AddEvent(ObjectEvent.PlayerInputKeyDown, eventfunc, nil, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddEvent(ObjectEvent.PlayerInputKeyClick, eventfunc, nil, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddEvent(ObjectEvent.PlayerInputKeyOnPress, eventfunc, nil, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddEvent(ObjectEvent.PlayerInputKeyUp, eventfunc, nil, KeyCode.Q) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddEvent(ObjectEvent.ObjectMotionStateChange, eventfunc, nil, RoleMotion.Walk) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddEvent(ObjectEvent.ObjectMotionStateChangeEnd, eventfunc, nil, RoleMotion.Walk) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddEvent(ObjectEvent.ObjectChangeAttr, eventfunc, nil, RoleAttr.CurHp) -- 自主修改 eventfunc 和 过滤枚举
> - self:AddEvent(ObjectEvent.ObjectAttrStateChange, eventfunc, nil, Ability.Walking) -- 自主修改 eventfunc 和 过滤枚举

简单示例：

```lua
--这个脚本的作用是当玩家点击草块时，把草块变成钛合金
-- 官方定义的函数，不能修改变动
local Script = {}
-- 组件启动时调用
function Script:OnStart()
    -- 玩家点击方块事件
    self:AddEvent(ObjectEvent.PlayerClickBlock, self.Player_Click)
    --AddEvent(ObjectEvent.PlayerClickBlock是官方提供的事件监听，可以在wiki中查看更多的事件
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

<a id="玩家"></a>
## 玩家

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [ObjectEvent.PlayerEnterGame](#objectevent-playerentergame) | 当 此玩家 进入游戏 |
| 1 | [ObjectEvent.PlayerLeaveGame](#objectevent-playerleavegame) | 当 此玩家 离开游戏 |
| 2 | [ObjectEvent.PlayerVictory](#objectevent-playervictory) | 当 此玩家 游戏胜利 |
| 3 | [ObjectEvent.PlayerDefeat](#objectevent-playerdefeat) | 当 此玩家 游戏失败 |
| 4 | [ObjectEvent.PlayerClickBlock](#objectevent-playerclickblock) | 当 此玩家 点击任意方块 |
| 5 | [ObjectEvent.PlayerClickPlayer](#objectevent-playerclickplayer) | 当 此玩家 点击任意玩家 |
| 6 | [ObjectEvent.PlayerClickMob](#objectevent-playerclickmob) | 当 此玩家 点击任意生物 |
| 7 | [ObjectEvent.PlayerClickProjectile](#objectevent-playerclickprojectile) | 当 此玩家 点击任意投掷物 |
| 8 | [ObjectEvent.PlayerClickDropItem](#objectevent-playerclickdropitem) | 当 此玩家 点击任意掉落物 |
| 9 | [ObjectEvent.PlayerClickEntity](#objectevent-playerclickentity) | 当 此玩家 点击任意实体 |
| 10 | [ObjectEvent.PlayerInputKeyClick](#objectevent-playerinputkeyclick) | 当 此玩家 点击 按键 |
| 11 | [ObjectEvent.PlayerInputKeyDown](#objectevent-playerinputkeydown) | 当 此玩家 按下 按键 |
| 12 | [ObjectEvent.PlayerInputKeyUp](#objectevent-playerinputkeyup) | 当 此玩家 抬起 按键 |
| 13 | [ObjectEvent.PlayerInputKeyOnPress](#objectevent-playerinputkeyonpress) | 当 此玩家 长按 按键 |
| 14 | [ObjectEvent.PlayerNewInputContent](#objectevent-playernewinputcontent) | 此玩家发送聊天信息 |
| 15 | [ObjectEvent.ObjectMotionStateChange](#objectevent-objectmotionstatechange) | 当 此玩家进入运动状态 |
| 16 | [ObjectEvent.ObjectMotionStateChangeEnd](#objectevent-objectmotionstatechangeend) | 当 此玩家离开运动状态 |
| 17 | [ObjectEvent.PlayerAddItem](#objectevent-playeradditem) | 当 此玩家获得道具 |
| 18 | [ObjectEvent.PlayerUseItem](#objectevent-playeruseitem) | 当 此玩家开始使用道具 |
| 19 | [ObjectEvent.PlayerChargeItemBegin](#objectevent-playerchargeitembegin) | 当 此玩家开始蓄力道具 |
| 20 | [ObjectEvent.PlayerConsumeItem](#objectevent-playerconsumeitem) | 当 此玩家消耗道具 |
| 21 | [ObjectEvent.PlayerPickUpItem](#objectevent-playerpickupitem) | 当 此玩家拾取道具 |
| 22 | [ObjectEvent.PlayerChargeItemEnd](#objectevent-playerchargeitemend) | 当 此玩家结束蓄力道具 |
| 23 | [ObjectEvent.PlayerShortcutChange](#objectevent-playershortcutchange) | 当 此玩家 快捷栏的 发生改变 |
| 24 | [ObjectEvent.PlayerShortcutAddItem](#objectevent-playershortcutadditem) | 当 此玩家 快捷栏的 放入道具 |
| 25 | [ObjectEvent.PlayerShortcutRemItem](#objectevent-playershortcutremitem) | 当 此玩家 快捷栏的 取出道具 |
| 26 | [ObjectEvent.PlayerBackPackChange](#objectevent-playerbackpackchange) | 当 此玩家 背包栏的 发生改变 |
| 27 | [ObjectEvent.PlayerBackPackAddItem](#objectevent-playerbackpackadditem) | 当 此玩家 背包栏的 放入道具 |
| 28 | [ObjectEvent.PlayerBackPackRemItem](#objectevent-playerbackpackremitem) | 当 此玩家 背包栏的 取出道具 |
| 29 | [ObjectEvent.PlayerEquipChange](#objectevent-playerequipchange) | 当 此玩家 装备栏的 发生改变 |
| 30 | [ObjectEvent.PlayerEquipAddItem](#objectevent-playerequipadditem) | 当 此玩家 装备栏的 放入道具 |
| 31 | [ObjectEvent.PlayerEquipRemItem](#objectevent-playerequipremitem) | 当 此玩家 装备栏的 取出道具 |
| 32 | [ObjectEvent.PlayerEquipOn](#objectevent-playerequipon) | 当 此玩家 穿上 装备 |
| 33 | [ObjectEvent.PlayerEquipOff](#objectevent-playerequipoff) | 当 此玩家 脱下 装备 |
| 34 | [ObjectEvent.PlayerRevive](#objectevent-playerrevive) | 此玩家复活 |
| 35 | [ObjectEvent.PlayerMoveOneBlockSize](#objectevent-playermoveoneblocksize) | 此玩家移动 |
| 36 | [ObjectEvent.PlayerInvateFriend](#objectevent-playerinvatefriend) | 此玩家邀请好友 |
| 37 | [ObjectEvent.PlayerSelectShortcut](#objectevent-playerselectshortcut) | 此玩家选中快捷栏 |

<a id="objectevent-playerentergame"></a>
### objectevent-playerentergame

- 事件描述： 当 此玩家 进入游戏
- 事件名： **ObjectEvent.PlayerEnterGame**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerleavegame"></a>
### objectevent-playerleavegame

- 事件描述： 当 此玩家 离开游戏
- 事件名： **ObjectEvent.PlayerLeaveGame**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="objectevent-playervictory"></a>
### objectevent-playervictory

- 事件描述： 当 此玩家 游戏胜利
- 事件名： **ObjectEvent.PlayerVictory**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerdefeat"></a>
### objectevent-playerdefeat

- 事件描述： 当 此玩家 游戏失败
- 事件名： **ObjectEvent.PlayerDefeat**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerclickblock"></a>
### objectevent-playerclickblock

- 事件描述： 当 此玩家 点击任意方块
- 事件名： **ObjectEvent.PlayerClickBlock**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |

<a id="objectevent-playerclickplayer"></a>
### objectevent-playerclickplayer

- 事件描述： 当 此玩家 点击任意玩家
- 事件名： **ObjectEvent.PlayerClickPlayer**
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

<a id="objectevent-playerclickmob"></a>
### objectevent-playerclickmob

- 事件描述： 当 此玩家 点击任意生物
- 事件名： **ObjectEvent.PlayerClickMob**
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

<a id="objectevent-playerclickprojectile"></a>
### objectevent-playerclickprojectile

- 事件描述： 当 此玩家 点击任意投掷物
- 事件名： **ObjectEvent.PlayerClickProjectile**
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

<a id="objectevent-playerclickdropitem"></a>
### objectevent-playerclickdropitem

- 事件描述： 当 此玩家 点击任意掉落物
- 事件名： **ObjectEvent.PlayerClickDropItem**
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

<a id="objectevent-playerclickentity"></a>
### objectevent-playerclickentity

- 事件描述： 当 此玩家 点击任意实体
- 事件名： **ObjectEvent.PlayerClickEntity**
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

<a id="objectevent-playerinputkeyclick"></a>
### objectevent-playerinputkeyclick

- 事件描述： 当 此玩家 点击 按键
- 事件名： **ObjectEvent.PlayerInputKeyClick**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerinputkeydown"></a>
### objectevent-playerinputkeydown

- 事件描述： 当 此玩家 按下 按键
- 事件名： **ObjectEvent.PlayerInputKeyDown**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerinputkeyup"></a>
### objectevent-playerinputkeyup

- 事件描述： 当 此玩家 抬起 按键
- 事件名： **ObjectEvent.PlayerInputKeyUp**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerinputkeyonpress"></a>
### objectevent-playerinputkeyonpress

- 事件描述： 当 此玩家 长按 按键
- 事件名： **ObjectEvent.PlayerInputKeyOnPress**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | vkey | 事件中的按键 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playernewinputcontent"></a>
### objectevent-playernewinputcontent

- 事件描述： 此玩家发送聊天信息
- 事件名： **ObjectEvent.PlayerNewInputContent**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | content | 事件中的字符串 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-objectmotionstatechange"></a>
### objectevent-objectmotionstatechange

- 事件描述： 当 此玩家进入运动状态
- 事件名： **ObjectEvent.ObjectMotionStateChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | playermotion | 玩家行为动作 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-objectmotionstatechangeend"></a>
### objectevent-objectmotionstatechangeend

- 事件描述： 当 此玩家离开运动状态
- 事件名： **ObjectEvent.ObjectMotionStateChangeEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | playermotion | 玩家行为动作 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playeradditem"></a>
### objectevent-playeradditem

- 事件描述： 当 此玩家获得道具
- 事件名： **ObjectEvent.PlayerAddItem**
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

<a id="objectevent-playeruseitem"></a>
### objectevent-playeruseitem

- 事件描述： 当 此玩家开始使用道具
- 事件名： **ObjectEvent.PlayerUseItem**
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

<a id="objectevent-playerchargeitembegin"></a>
### objectevent-playerchargeitembegin

- 事件描述： 当 此玩家开始蓄力道具
- 事件名： **ObjectEvent.PlayerChargeItemBegin**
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

<a id="objectevent-playerconsumeitem"></a>
### objectevent-playerconsumeitem

- 事件描述： 当 此玩家消耗道具
- 事件名： **ObjectEvent.PlayerConsumeItem**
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

<a id="objectevent-playerpickupitem"></a>
### objectevent-playerpickupitem

- 事件描述： 当 此玩家拾取道具
- 事件名： **ObjectEvent.PlayerPickUpItem**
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

<a id="objectevent-playerchargeitemend"></a>
### objectevent-playerchargeitemend

- 事件描述： 当 此玩家结束蓄力道具
- 事件名： **ObjectEvent.PlayerChargeItemEnd**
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

<a id="objectevent-playershortcutchange"></a>
### objectevent-playershortcutchange

- 事件描述： 当 此玩家 快捷栏的 发生改变
- 事件名： **ObjectEvent.PlayerShortcutChange**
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

<a id="objectevent-playershortcutadditem"></a>
### objectevent-playershortcutadditem

- 事件描述： 当 此玩家 快捷栏的 放入道具
- 事件名： **ObjectEvent.PlayerShortcutAddItem**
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

<a id="objectevent-playershortcutremitem"></a>
### objectevent-playershortcutremitem

- 事件描述： 当 此玩家 快捷栏的 取出道具
- 事件名： **ObjectEvent.PlayerShortcutRemItem**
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

<a id="objectevent-playerbackpackchange"></a>
### objectevent-playerbackpackchange

- 事件描述： 当 此玩家 背包栏的 发生改变
- 事件名： **ObjectEvent.PlayerBackPackChange**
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

<a id="objectevent-playerbackpackadditem"></a>
### objectevent-playerbackpackadditem

- 事件描述： 当 此玩家 背包栏的 放入道具
- 事件名： **ObjectEvent.PlayerBackPackAddItem**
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

<a id="objectevent-playerbackpackremitem"></a>
### objectevent-playerbackpackremitem

- 事件描述： 当 此玩家 背包栏的 取出道具
- 事件名： **ObjectEvent.PlayerBackPackRemItem**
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

<a id="objectevent-playerequipchange"></a>
### objectevent-playerequipchange

- 事件描述： 当 此玩家 装备栏的 发生改变
- 事件名： **ObjectEvent.PlayerEquipChange**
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

<a id="objectevent-playerequipadditem"></a>
### objectevent-playerequipadditem

- 事件描述： 当 此玩家 装备栏的 放入道具
- 事件名： **ObjectEvent.PlayerEquipAddItem**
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

<a id="objectevent-playerequipremitem"></a>
### objectevent-playerequipremitem

- 事件描述： 当 此玩家 装备栏的 取出道具
- 事件名： **ObjectEvent.PlayerEquipRemItem**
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

<a id="objectevent-playerequipon"></a>
### objectevent-playerequipon

- 事件描述： 当 此玩家 穿上 装备
- 事件名： **ObjectEvent.PlayerEquipOn**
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

<a id="objectevent-playerequipoff"></a>
### objectevent-playerequipoff

- 事件描述： 当 此玩家 脱下 装备
- 事件名： **ObjectEvent.PlayerEquipOff**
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

<a id="objectevent-playerrevive"></a>
### objectevent-playerrevive

- 事件描述： 此玩家复活
- 事件名： **ObjectEvent.PlayerRevive**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | defaultvalue | 自定义数值数据 |
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playermoveoneblocksize"></a>
### objectevent-playermoveoneblocksize

- 事件描述： 此玩家移动
- 事件名： **ObjectEvent.PlayerMoveOneBlockSize**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerinvatefriend"></a>
### objectevent-playerinvatefriend

- 事件描述： 此玩家邀请好友
- 事件名： **ObjectEvent.PlayerInvateFriend**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x,y,z | 事件中的位置 |
  | toobjid | 事件中的目标对象 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-playerselectshortcut"></a>
### objectevent-playerselectshortcut

- 事件描述： 此玩家选中快捷栏
- 事件名： **ObjectEvent.PlayerSelectShortcut**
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

<a id="方块"></a>
## 方块

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [ObjectEvent.BlockAdd](#objectevent-blockadd) | 此类方块被创建 |
| 1 | [ObjectEvent.BlockClicked](#objectevent-blockclicked) | 当此类方块被被点击 |
| 2 | [ObjectEvent.BlockRemove](#objectevent-blockremove) | 当此类方块被被破坏 |
| 3 | [ObjectEvent.BlockDigBegin](#objectevent-blockdigbegin) | 当此类方块被被挖掘 |
| 4 | [ObjectEvent.BlockDigEnd](#objectevent-blockdigend) | 当此类方块被被挖掘完毕 |
| 5 | [ObjectEvent.BlockDigCancel](#objectevent-blockdigcancel) | 当此类方块被被挖掘中断 |
| 6 | [ObjectEvent.OnInteract](#objectevent-oninteract) | 当此类方块开关状态发生改变 |
| 7 | [ObjectEvent.BlockChangeColor](#objectevent-blockchangecolor) | 当此类方块颜色发生改变 |
| 8 | [ObjectEvent.BlockChangeDir](#objectevent-blockchangedir) | 当此类方块方向发生改变 |
| 9 | [ObjectEvent.BlockContainerChange](#objectevent-blockcontainerchange) | 当 储存容器 内 发生改变 |
| 10 | [ObjectEvent.BlockContainerPutIn](#objectevent-blockcontainerputin) | 当 储存容器 内 放入道具 |
| 11 | [ObjectEvent.BlockContainerTakeOut](#objectevent-blockcontainertakeout) | 当 储存容器 内 取出道具 |

<a id="objectevent-blockadd"></a>
### objectevent-blockadd

- 事件描述： 此类方块被创建
- 事件名： **ObjectEvent.BlockAdd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockclicked"></a>
### objectevent-blockclicked

- 事件描述： 当此类方块被被点击
- 事件名： **ObjectEvent.BlockClicked**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | actorid | 触发事件的生物类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockremove"></a>
### objectevent-blockremove

- 事件描述： 当此类方块被被破坏
- 事件名： **ObjectEvent.BlockRemove**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | actorid | 触发事件的生物类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockdigbegin"></a>
### objectevent-blockdigbegin

- 事件描述： 当此类方块被被挖掘
- 事件名： **ObjectEvent.BlockDigBegin**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | actorid | 触发事件的生物类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockdigend"></a>
### objectevent-blockdigend

- 事件描述： 当此类方块被被挖掘完毕
- 事件名： **ObjectEvent.BlockDigEnd**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | actorid | 触发事件的生物类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockdigcancel"></a>
### objectevent-blockdigcancel

- 事件描述： 当此类方块被被挖掘中断
- 事件名： **ObjectEvent.BlockDigCancel**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventobjid | 触发事件的对象 |
  | actorid | 触发事件的生物类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-oninteract"></a>
### objectevent-oninteract

- 事件描述： 当此类方块开关状态发生改变
- 事件名： **ObjectEvent.OnInteract**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockchangecolor"></a>
### objectevent-blockchangecolor

- 事件描述： 当此类方块颜色发生改变
- 事件名： **ObjectEvent.BlockChangeColor**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockchangedir"></a>
### objectevent-blockchangedir

- 事件描述： 当此类方块方向发生改变
- 事件名： **ObjectEvent.BlockChangeDir**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockcontainerchange"></a>
### objectevent-blockcontainerchange

- 事件描述： 当 储存容器 内 发生改变
- 事件名： **ObjectEvent.BlockContainerChange**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | itemid | 事件中的道具类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockcontainerputin"></a>
### objectevent-blockcontainerputin

- 事件描述： 当 储存容器 内 放入道具
- 事件名： **ObjectEvent.BlockContainerPutIn**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | itemid | 事件中的道具类型 |
  | eventworldid | 事件中的星球 |

<a id="objectevent-blockcontainertakeout"></a>
### objectevent-blockcontainertakeout

- 事件描述： 当 储存容器 内 取出道具
- 事件名： **ObjectEvent.BlockContainerTakeOut**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | x,y,z | 事件中的位置 |
  | blockid | 事件中的方块类型 |
  | itemid | 事件中的道具类型 |
  | eventworldid | 事件中的星球 |

<a id="对象"></a>
## 对象

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [ObjectEvent.OnPropertyChange](#objectevent-onpropertychange) | 当对象的当前组件属性发生改变 |
| 1 | [ObjectEvent.ObjectPlayAnim](#objectevent-objectplayanim) | 当此对象播放动画时 |

<a id="objectevent-onpropertychange"></a>
### objectevent-onpropertychange

- 事件描述： 当对象的当前组件属性发生改变
- 事件名： **ObjectEvent.OnPropertyChange**
- 事件传参： 无

<a id="objectevent-objectplayanim"></a>
### objectevent-objectplayanim

- 事件描述： 当此对象播放动画时
- 事件名： **ObjectEvent.ObjectPlayAnim**
- 事件传参： eventworldid | 事件中的星球
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | actorid | 触发事件的生物类型 |
  | x,y,z | 事件中的位置 |
  ```
    |   事件中的动作
  ```

<a id="角色"></a>
## 角色

| 序号 | 事件名 | 事件名描述 |
|---|---|---|
| 0 | [ObjectEvent.ObjectCollideByPlayer](#objectevent-objectcollidebyplayer) | 当 此角色和任意玩家 碰撞开始 |
| 1 | [ObjectEvent.ObjectCollideByMob](#objectevent-objectcollidebymob) | 当 此角色和任意生物 碰撞开始 |
| 2 | [ObjectEvent.ObjectCollideByMissile](#objectevent-objectcollidebymissile) | 当 此角色和任意投掷物 碰撞开始 |
| 3 | [ObjectEvent.ObjectCollideByDropItem](#objectevent-objectcollidebydropitem) | 当 此角色和任意掉落物 碰撞开始 |
| 4 | [ObjectEvent.ObjectCollideByEntity](#objectevent-objectcollidebyentity) | 当 此角色和任意实体 碰撞开始 |
| 5 | [ObjectEvent.ObjectCollideByAreaObj](#objectevent-objectcollidebyareaobj) | 当 此角色和任意区域 碰撞开始 |
| 6 | [ObjectEvent.ObjectBeClick](#objectevent-objectbeclick) | 此角色被玩家点击 |
| 7 | [ObjectEvent.ObjectBeHurt](#objectevent-objectbehurt) | 当 此角色 受到伤害 |
| 8 | [ObjectEvent.ObjectDie](#objectevent-objectdie) | 当 此角色 被击败 |
| 9 | [ObjectEvent.ObjectAttack](#objectevent-objectattack) | 当 此角色开始攻击 |
| 10 | [ObjectEvent.ObjectAttackHit](#objectevent-objectattackhit) | 当 此角色攻击命中 |
| 11 | [ObjectEvent.ObjectDefeat](#objectevent-objectdefeat) | 当 此角色击败目标 |
| 12 | [ObjectEvent.ObjectDamage](#objectevent-objectdamage) | 当 此角色造成伤害 |
| 13 | [ObjectEvent.ObjectAddBuff](#objectevent-objectaddbuff) | 当 此角色获得 状态 |
| 14 | [ObjectEvent.ObjectRemoveBuff](#objectevent-objectremovebuff) | 当 此角色失去 状态 |
| 15 | [ObjectEvent.ObjectAttrStateChange](#objectevent-objectattrstatechange) | 当此角色权限改变 |
| 16 | [ObjectEvent.ObjectChangeAttr](#objectevent-objectchangeattr) | 当此角色属性改变 |
| 17 | [ObjectEvent.ObjectMountActor](#objectevent-objectmountactor) | 此角色骑乘 |
| 18 | [ObjectEvent.ObjectDismountActor](#objectevent-objectdismountactor) | 此角色取消骑乘 |

<a id="objectevent-objectcollidebyplayer"></a>
### objectevent-objectcollidebyplayer

- 事件描述： 当 此角色和任意玩家 碰撞开始
- 事件名： **ObjectEvent.ObjectCollideByPlayer**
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

<a id="objectevent-objectcollidebymob"></a>
### objectevent-objectcollidebymob

- 事件描述： 当 此角色和任意生物 碰撞开始
- 事件名： **ObjectEvent.ObjectCollideByMob**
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

<a id="objectevent-objectcollidebymissile"></a>
### objectevent-objectcollidebymissile

- 事件描述： 当 此角色和任意投掷物 碰撞开始
- 事件名： **ObjectEvent.ObjectCollideByMissile**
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

<a id="objectevent-objectcollidebydropitem"></a>
### objectevent-objectcollidebydropitem

- 事件描述： 当 此角色和任意掉落物 碰撞开始
- 事件名： **ObjectEvent.ObjectCollideByDropItem**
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

<a id="objectevent-objectcollidebyentity"></a>
### objectevent-objectcollidebyentity

- 事件描述： 当 此角色和任意实体 碰撞开始
- 事件名： **ObjectEvent.ObjectCollideByEntity**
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

<a id="objectevent-objectcollidebyareaobj"></a>
### objectevent-objectcollidebyareaobj

- 事件描述： 当 此角色和任意区域 碰撞开始
- 事件名： **ObjectEvent.ObjectCollideByAreaObj**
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

<a id="objectevent-objectbeclick"></a>
### objectevent-objectbeclick

- 事件描述： 此角色被玩家点击
- 事件名： **ObjectEvent.ObjectBeClick**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | toobjid | 事件中的目标对象 |
  | actorid | 触发事件的生物类型 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-objectbehurt"></a>
### objectevent-objectbehurt

- 事件描述： 当 此角色 受到伤害
- 事件名： **ObjectEvent.ObjectBeHurt**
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

<a id="objectevent-objectdie"></a>
### objectevent-objectdie

- 事件描述： 当 此角色 被击败
- 事件名： **ObjectEvent.ObjectDie**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-objectattack"></a>
### objectevent-objectattack

- 事件描述： 当 此角色开始攻击
- 事件名： **ObjectEvent.ObjectAttack**
- 事件传参：
  | 参数名 | 说明 |
  |---|---|
  | eventobjid | 触发事件的对象 |
  | x | 事件中位置X |
  | y | 事件中位置Y |
  | z | 事件中位置Z |
  | eventworldid | 事件中的星球 |

<a id="objectevent-objectattackhit"></a>
### objectevent-objectattackhit

- 事件描述： 当 此角色攻击命中
- 事件名： **ObjectEvent.ObjectAttackHit**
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

<a id="objectevent-objectdefeat"></a>
### objectevent-objectdefeat

- 事件描述： 当 此角色击败目标
- 事件名： **ObjectEvent.ObjectDefeat**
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

<a id="objectevent-objectdamage"></a>
### objectevent-objectdamage

- 事件描述： 当 此角色造成伤害
- 事件名： **ObjectEvent.ObjectDamage**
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

<a id="objectevent-objectaddbuff"></a>
### objectevent-objectaddbuff

- 事件描述： 当 此角色获得 状态
- 事件名： **ObjectEvent.ObjectAddBuff**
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

<a id="objectevent-objectremovebuff"></a>
### objectevent-objectremovebuff

- 事件描述： 当 此角色失去 状态
- 事件名： **ObjectEvent.ObjectRemoveBuff**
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

<a id="objectevent-objectattrstatechange"></a>
### objectevent-objectattrstatechange

- 事件描述： 当此角色权限改变
- 事件名： **ObjectEvent.ObjectAttrStateChange**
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

<a id="objectevent-objectchangeattr"></a>
### objectevent-objectchangeattr

- 事件描述： 当此角色属性改变
- 事件名： **ObjectEvent.ObjectChangeAttr**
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

<a id="objectevent-objectmountactor"></a>
### objectevent-objectmountactor

- 事件描述： 此角色骑乘
- 事件名： **ObjectEvent.ObjectMountActor**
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

<a id="objectevent-objectdismountactor"></a>
### objectevent-objectdismountactor

- 事件描述： 此角色取消骑乘
- 事件名： **ObjectEvent.ObjectDismountActor**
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
