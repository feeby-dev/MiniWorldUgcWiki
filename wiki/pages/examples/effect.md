> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/examples/effect.html>（抓取于 2026-12-23）
> 可见性：🔒 隐藏页面：未发现从官网公开入口可达的链接，接口可用性需自行验证

<a id="状态组件脚本"></a>
# 状态组件脚本

```lua
local Script = {}

--属性定义
Script.propertys = {
    addHp = {
    	type = Mini.Number,
    	default = 10,--默认值
    	displayName = "增加的血量",
    },

    interval = {
    	type = Mini.Number,
    	default = 3,--默认值
    	displayName = "间隔时间",
    },
}

-- 组件启动时调用
function Script:OnStart()
    -- 每N秒加血一次
    --[[
    if self.interval and self.interval > 0 then
        self:DoPeriodicTask(self.OnPeriodicTask, self.interval)
    end
    ]]
end

function Script:OnPeriodicTask()
    if self.addHp then
        -- 增加当前对象血量
        Actor:AddHp(self:GetGameObjectId(), self.addHp)
        Actor:PlayBodyParticleById(self:GetGameObjectId(), 1005, 1)
    end
end

return Script
```
