> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/examples/block.html>（抓取于 2026-12-23）
> 可见性：🔒 隐藏页面：未发现从官网公开入口可达的链接，接口可用性需自行验证

<a id="实体组件脚本"></a>
# 实体组件脚本

```lua
local Script = {}

--属性定义
Script.propertys = {
    varNum = {
    	type = Mini.Number,
    	default = 120,--默认值
    	displayName = "数值",
    },

}

-- 需要开放给别的组件访问的函数需要配置
Script.openFnArgs = {

}

-- 组件启动时调用
function Script:OnStart()
    -- 监听个体事件 当组件挂载实体被右键交互
    -- self:AddEvent(ObjectEvent.OnInteract, self.OnInteract)

    -- 监听个体自定事件（只会同个实例对象内才能触发）
    -- self:AddEvent("msg123", self.OnEvent)

    --[[
    -- 启动定时器， 每3秒执行1次
    self.task = self:DoPeriodicTask(self.OnPeriodicTask, 3)

    --self.task:Pause()    -- 暂停定时器
    --self.task:Resume()   -- 恢复定时器
    --self.task:Cancel()   -- 取消定时器
    ]]
end

function Script:OnInteract(event)
    print("当前实体右键交互")

    -- 发送个体内部自定义事件示例
    self:PushEvent("msg123", 1, 2, 3)
end

function Script:OnEvent(event, arg1, arg2, arg3)
    --输出到调试窗口日志
    print("收事件msg123 ", arg1, arg2, arg3)
end

function Script:OnPeriodicTask()
    print("定时器执行")
end

return Script
```
