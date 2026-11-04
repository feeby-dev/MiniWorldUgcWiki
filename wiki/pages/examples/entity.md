> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/examples/entity.html>（抓取于 2026-11-04）

# 方块组件脚本

```lua
local Script = {}

--属性定义
Script.propertys = {
    dropItem = {
    	type = Mini.Item,
        default = 100,
    	displayName = "掉落物品",
    },

    dropItemNum = {
    	type = Mini.Number,
        default = 1,
    	displayName = "掉落数量",
    },
}

-- 需要开放给别的组件访问的函数需要配置
Script.openFnArgs = {

}

function Script:OnStart()
    -- 监听方块类别事件 当此类方块被破坏时候
    -- self:AddEvent(ObjectEvent.BlockRemove, self.OnBlockRemove)
end

function Script:OnBlockRemove(event)
    print("当此类方块被破坏")

    -- 在破坏的方块上生成掉落物
    if self.dropItem and self.dropItemNum then
        GameObject:CreatePrefab(ObjType.DropItem, self.dropItem, event.x, event.y, event.z, self.dropItemNum)
    end
end

return Script
```
