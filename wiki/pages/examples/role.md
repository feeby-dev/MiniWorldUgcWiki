> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/examples/role.html>（抓取于 2026-12-23）
> 可见性：🔒 隐藏页面：未发现从官网公开入口可达的链接，接口可用性需自行验证

<a id="角色组件脚本"></a>
# 角色组件脚本

```lua
local Script = {}

--属性定义
Script.propertys = {
    varNum = {
    	type = Mini.Number,
    	default = 99,--默认值
    	displayName = "数值",
    },

    varStr = {
    	type = Mini.String,
    	default = "你好！",--默认值
    	displayName = "文本",
    },
}

-- 需要开放给别的组件访问的函数需要配置
Script.openFnArgs = {
    --[[
    -- 函数开放配置示例
    Add = {
            returnType = Mini.Number,   -- 返回值（不填则为无返回值）
            displayName = "函数别名",   -- 代码块上显示的别名（不填缺省则显示函数名）
            params = {Mini.Number, Mini.Number},-- 参数列表类型（不填则为无参数）
        },
    ]]
}

-- 组件启动时调用
function Script:OnStart()
    -- 监听个体事件 当组件挂载角色被打
    -- self:AddEvent(ObjectEvent.ObjectBeHurt, self.OnObjectBeHurt)

    -- 监听个体自定事件（只会同个实例对象内才能触发）
    -- self:AddEvent("msg123", self.OnEvent)

    -- 调用自定义函数
    -- local ret = self:Add(1, 2)

    -- 修改属性值
    -- self.varStr = "测试属性值"

    -- 输出组件上定义的属性变量
    -- print(self.varNum, self.varStr)

    --[[
    -- 操作当前对象的其他组件示例
    local hpCmp = self:GetComponent("HP") -- 获取血量组件
    if hpCmp then
        hpCmp.hp = self.varNum or 100 -- 使用组件上的属性设置血量
    end
    ]]

    --[[
    -- 启动定时器， 每3秒执行1次
    self.task = self:DoPeriodicTask(self.OnPeriodicTask, 3)

    --self.task:Pause()    -- 暂停定时器
    --self.task:Resume()   -- 恢复定时器
    --self.task:Cancel()   -- 取消定时器
    ]]
end

function Script:OnObjectBeHurt(event)
    print("当前角色受到伤害")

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

-- 函数定义示例
function Script:Add(A, B)
    if A and B then
        return A + B
    end
end

return Script
```
