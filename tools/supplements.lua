---@meta
-- 非官方补充定义
--
-- 官方 Wiki 没有记载、但引擎里确实存在的接口。依据是官方脚本源码（services/data.lua、
-- componentdef.lua）。gen_extension.py 会把本文件原样复制进插件的类型定义里。
-- 官方文档补上之后，这里对应的条目应当删掉。


---@class Data
---（非官方补充）二维表变量接口。官方源码 services/data.lua 中 `Data.Table` 就是 `Table` 服务，Wiki 未记载这个入口
---@field Table Table


--- （非官方补充）方块被放置。官方 Wiki 未记载此事件，取值来自官方源码 componentdef.lua
---
--- 回调参数与 `TriggerEvent.BlockAdd` 相近：`eventobjid`（放置者）、`blockid`、`x`、`y`、`z`、`eventworldid`
TriggerEvent.BlockPlaceBy = "Block.PlaceBy"
