> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/quickin/ComponentInstruction.html>（抓取于 2026-12-23）
> 可见性：🔒 隐藏页面：未发现从官网公开入口可达的链接，接口可用性需自行验证

<a id="组件介绍"></a>
# 组件介绍

相信通过前文：[MOD工作原理](ModInstruction.md) 的介绍，你已经了解了MOD的工作原理，那么落到工具上，我们是怎么具体展开制作的呢。

假如游戏就是一场舞台剧，那么演员在舞台表演的时候，就需要不断地调用仓库里的物品，在编辑器里面这些物品就是**“资源”**和**“组件”**。我们可以通过下面这张图了解整个工具的结构。

![](https://minioss.mini1.cn/images/590beb1ad9dae5ae022a3566f8547296.PNG)

---

<a id="_1-世界编辑"></a>
## 1. 世界编辑

![](https://minioss.mini1.cn/images/5d00f3c877c81757421971358038f119.png)

点击**玩法**，我们可以对世界进行基本设定。包括对时间、天气、天空盒、滤镜、音乐音效、生物生成规则、开局设定、重生规则、界面等等基本设置。

![](https://minioss.mini1.cn/images/564d7dbab3935c922e07c3b1a96634fc.png)

另外在**资源背包**里，仍有一部分内容也属于这个世界的运转规则和资源，我们导入或编辑之后，可以使用触发器或者组件来调用他们。

其中配方和熔炼属于迷你世界冒险里面的特有规则，配方是工作台或者秘银锅等的合成配方配置，而熔炼则是配置冶炼台的可燃烧材料、冶炼材料和熔炼产出。

---

<a id="_2-对象编辑"></a>
## 2. 对象编辑

![](https://minioss.mini1.cn/images/d803518ae08aefc02fcef02aa26371fa.png)

点开**资源背包**，我们可以看到一系列官方已经预制好的对象（类型包括：方块、道具、玩法、生物、实体、玩家），选中后点击右下角编辑可以进行修改。也可以通过点击新建，增加新的对象。

> 注意：
>
> 1. 玩法类型的对象预制的逻辑比较特殊，因此不开放通用编辑。
> 2. 每一种类型可编辑内容都会有差异，因此新建时需要选择创建的类型。

编辑好的对象，可以通过以下方法放置到场景里：

<a id="a-通过快捷栏放置"></a>
### A. 通过快捷栏放置

![](https://minioss.mini1.cn/images/4fcf9fa282cf74331257ca78a9542ff8.png)

**方块、生物和部分玩法类型对象**是可以直接通过快捷栏放置在场景中的，只需要将对应的对象放入快捷栏，准心对准地面右键放置即可完成。

<a id="b-通过-选择-模式放置"></a>
### B. 通过“选择”模式放置

![](https://minioss.mini1.cn/images/d06c8ca5c96ea1d4238463fca3bf0f86.png)

切换到选择模式后，可以通过右上角加号，放置**生物、实体类型的对象**。选中需要放置的对象，点击场景就可以完成放置，还可以继续点击对象，进行大小位置的调整深入编辑。

<a id="c-通过逻辑放置"></a>
### C. 通过逻辑放置

![](https://minioss.mini1.cn/images/95cac1e17983d7056354a104d5f186ed.png)

**所有对象**都可以通过触发器、Lua放置。道具类型的对象目前无法直接放置在场景里，但是可以通过逻辑创建掉落物、投掷物的方式放置到场景当中。

---

<a id="_3-界面编辑"></a>
## 3. 界面编辑

![](https://minioss.mini1.cn/images/3bf7cad7297728aba659db2b2df61a67.png)

界面边界可以通过**“界面”**或**“资源背包”**入口进入，编辑的操作方法和2.0工具一致。详细教程：[UI编辑器](https://dev-wiki.mini1.cn/wiki/673b36183ffc6baf0859d3a1)

---

<a id="_4-资源管理"></a>
## 4. 资源管理

![](https://minioss.mini1.cn/images/d0f8351883b0c863d6ed20f7f3a2ad6d.png)

资源主要指模型、图片、音频、蓝图等视听素材，作为整个“舞台剧”的“仓库”，它们统一放在**资源背包**里管理。目前背包不显示官方统一提供的资源素材，只显示作者导入的资源素材。点击右上角的管理，可以对资源进行新增和删除操作。

> 注意：
>
> 1. 资源删除后，会影响引用了此资源的对象，因此需要慎重操作；
> 2. 蓝图需要使用道具“蓝图生成器”来创建。教程：[蓝图生成器](https://dev-wiki.mini1.cn/wiki/673b36143ffc6baf0859d31f)

---

<a id="_5-组件编辑"></a>
## 5. 组件编辑

![](https://minioss.mini1.cn/images/aca338113b9a826cf69e0fc2d42f907d.png)

进入对象或者世界编辑后，我们可以看到它们身上都挂载了许多组件。这些组件可以控制对象的外观、属性、物理特性、行为逻辑等等，给“舞台”上的“演员”赋予了生命。

![](https://minioss.mini1.cn/images/72c7fa3a5e06ea2472ae95ad31f03849.png)

官方提供了一些封装好的组件，我们可以通过**组件面板**直接更改对象的属性。也可以卸载掉一些不需要使用的组件。

![](https://minioss.mini1.cn/images/3522efe4137a576ce374c4d0d1ed67ea.png)

如果官方组件不能满足需求，我们也可以通过添加**触发器组件**来制作新的组件。（对于触发器高手来说，通过把同类型的逻辑封装成组件，可以让我们的代码更加精简易于管理。）如果不了解触发器可以查看 [触发器文档](https://dev-wiki.mini1.cn/wiki/673c3d9ccefa71a29093f9b6)

例如：我们制作一个掉落物组件，来设置不同的生物被击败后，掉落不同的物品。

```lua
local Script = {}

--属性定义
Script.propertys = {
    varNum = {
    	type = Mini.Number, --定义了一个数值类型的参数
    	default = 2,--默认值
    	displayName = "掉落物数值",
    },
    varItem = {
    	type = Mini.Item,-- --定义了一个道具类型的参数
    	default = 11668,-- 默认值
    	displayName = "掉落物道具",-- 属性别名
    	sort = 2,
    	-- tips = "属性作用提示",
    },

}

-- 组件启动时调用
function Script:OnStart()
    -- 监听个体事件 当此对象被击败时触发
    self:AddEvent(ObjectEvent.ObjectDie, self.OnObjectDie)
    -- ObjectEvent.ObjectDie为官方事件，可以在wiki的事件库中查看更多事件
    -- self.OnObjectDie 为下方自定义的一个函数
end

function Script:OnObjectDie(event)
    GameObject:CreatePrefab(ObjType.DropItem, self.varItem, event.x,event.y+1,event.z, self.varNum)
end

return Script
```

**视频教程**

所有自定义的组件，除了在编辑对象时使用之外，还可以在**资源背包**里统一编辑管理。（此处编辑组件，会影响所有调用了这个组件的对象）

![](https://minioss.mini1.cn/images/64b6ad6658647174fd0090712e8f5549.png)
