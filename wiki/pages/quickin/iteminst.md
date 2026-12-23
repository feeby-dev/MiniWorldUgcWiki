> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/quickin/iteminst.html>（抓取于 2026-12-23）
> 可见性：官网侧栏可达

<a id="道具实例介绍"></a>
# 道具实例介绍

<a id="什么是道具实例"></a>
## 什么是道具实例

道具实例是存在于格子上的道具数据，它是从道具模板创建的。每个道具实例都有自己的属性，这些属性可以在游戏中被修改或更新。

目前暂时只有模型组件和枪械组件支持道具实例的相关功能。使用创建道具实例的接口来创建，道具实例会带有模型组件相关属性；使用创建枪械道具实例的接口来创建，道具实例会带有模型组件和枪械组件的相关属性。

使用道具实例功能，可以制作出枪械修改等玩法。

<a id="创建道具实例"></a>
## 创建道具实例

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [CreateItemInstInBackpack(...)](../apis/backpack.md#createiteminstinbackpack) | 在玩家的背包内创建一个道具实例 |
| 2 | [CreateGunInBackpack(...)](../apis/backpack.md#createguninbackpack) | 在玩家的背包内创建一把实例化的枪械 |
| 3 | [CreateItemInstInWorld(...)](../apis/item.md#createiteminstinworld) | 在位置上创建道具实例的掉落物 |
| 4 | [CreateGunInWorld(...)](../apis/item.md#createguninworld) | 在位置上创建枪械道具实例的掉落物 |

<a id="获取道具实例或id"></a>
## 获取道具实例或ID

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [GetDropItemInstanceId(...)](../apis/actor.md#getdropiteminstanceid) | 根据掉落物objid获取道具实例id |
| 2 | [GetItemIdByInstanceId(...)](../apis/item.md#getitemidbyinstanceid) | 根据道具实例ID获取道具ID |
| 3 | [GetResIdByInstanceId(...)](../apis/item.md#getresidbyinstanceid) | 根据道具实例ID获取预制ID |
| 4 | [GetAllBackPackInstanceIds(...)](../apis/backpack.md#getallbackpackinstanceids) | 获取指定背包中所有道具实例 |
| 5 | [GetInstIdByGridIndex(...)](../apis/backpack.md#getinstidbygridindex) | 根据背包索引获取道具实例id |
| 6 | [GetGunInstIdInBackpack(...)](../apis/backpack.md#getguninstidinbackpack) | 获取背包所有实例化的枪械 |
| 7 | [GetAllStorageItemInstanceIds(...)](../apis/worldcontainer.md#getallstorageiteminstanceids) | 获取储物箱里所有的道具实例（只取通过接口创建的道具实例） |
| 8 | [GetStorageItemInstanceId(...)](../apis/worldcontainer.md#getstorageiteminstanceid) | 获取储物箱内指定格子的道具实例ID |

<a id="获取和修改道具实例属性"></a>
## 获取和修改道具实例属性

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [ModifyGunAttribute(...)](../apis/item.md#modifygunattribute) | 修改枪械道具实例的属性 |
| 2 | [GetGunAttribute(...)](../apis/item.md#getgunattribute) | 获取枪械道具实例的属性 |
| 3 | [GetGunPrefabAttribute(...)](../apis/item.md#getgunprefabattribute) | 获取枪预制的属性 |
| 4 | [AddSubModelPart(...)](../apis/item.md#addsubmodelpart) | 给道具实例添加一个模型子部件 |
| 5 | [DeleteSubModelPart(...)](../apis/item.md#deletesubmodelpart) | 删除一个道具实例的模型子部件 |
| 6 | [ReplaceSubModelPart(...)](../apis/item.md#replacesubmodelpart) | 修改一个道具实例的模型子部件 |
| 7 | [SetStringCustomData(...)](../apis/item.md#setstringcustomdata) | 设置道具实例的自定义数据string |
| 8 | [SetBoolCustomData(...)](../apis/item.md#setboolcustomdata) | 设置道具实例的自定义数据bool |
| 9 | [SetNumberCustomData(...)](../apis/item.md#setnumbercustomdata) | 设置道具实例的自定义数据number |
| 10 | [SetObjCustomData(...)](../apis/item.md#setobjcustomdata) | 设置道具实例的自定义数据Object |
| 11 | [SetArrayCustomData(...)](../apis/item.md#setarraycustomdata) | 设置道具实例的自定义数据Array |
| 12 | [GetStringCustomData(...)](../apis/item.md#getstringcustomdata) | 获取道具实例的自定义数据string |
| 13 | [GetBoolCustomData(...)](../apis/item.md#getboolcustomdata) | 获取道具实例的自定义数据bool |
| 14 | [GetNumberCustomData(...)](../apis/item.md#getnumbercustomdata) | 获取道具实例的自定义数据number |
| 15 | [GetObjCustomData(...)](../apis/item.md#getobjcustomdata) | 获取道具实例的自定义数据Object |
| 16 | [GetArrayCustomData(...)](../apis/item.md#getarraycustomdata) | 获取道具实例的自定义数据Array |

<a id="在界面模型装载器上显示道具实例的模型"></a>
## 在界面模型装载器上显示道具实例的模型

SetLoaderModel

- 参数及类型：
  - playerid:[**`number`**](../apis/global.md#lua%E5%8E%9F%E7%94%9F%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B)玩家ID
  - uiid:[**`string`**](../apis/global.md#lua%E5%8E%9F%E7%94%9F%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B)界面ID
  - elementid:[**`string`**](../apis/global.md#lua%E5%8E%9F%E7%94%9F%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B)元件ID
  - modleName:[**`string`**](../apis/global.md#lua%E5%8E%9F%E7%94%9F%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B)模型名称
- 返回值及类型：
  - ret:[**`bool`**](../apis/global.md#lua%E5%8E%9F%E7%94%9F%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B)是否成功
- 该方法的主要作用： 设置装载器的模型（调用道具实例的模型：模型名称填ItemInstance_道具实例id）
- 具体使用案例如下：

```
    local isSuccess = CustomUI:SetLoaderModel(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_5", "ItemInstance_15864891562")
```

<a id="注意"></a>
## 注意

格子数据同步问题：道具实例的数据是存在于背包格子上的，修改了格子数据后，会按照一定的时间间隔同步。如果修改格子数据后立刻通知客机刷新界面，则会出现客机还没收到同步数据就刷新的情况，会导致客机显示模型没变化。解决办法是修改格子数据后等待一小会，例如0.5秒，再通知客机刷新界面。
