> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/planetsoundsetting.html>（抓取于 2026-11-04）

# 星球声音组件接口 `PlanetSoundSetting`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [SetBackgroundMusic(...)](#setbackgroundmusic) | 设置背景音乐 |
| 2 | [GetBackgroundMusic(...)](#getbackgroundmusic) | 获取背景音乐 |

## SetBackgroundMusic

- 参数及类型：
  - value:[**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) 声音ID，默认35443；0、-1002、空串或其他类型回退默认音乐。
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：有所属World时保存音乐并为当前主玩家请求循环播放（音量100、音调1.0）；先停止本机音乐管理器的当前音乐。直接调用不检查主玩家是否在本星球，返回值不反馈播放结果。
- 具体使用案例如下：

```lua
-- 请先按参数说明准备：value
local component = self:GetComponent("PlanetSoundSetting")
if component then
    component:SetBackgroundMusic(value)
end
```

## GetBackgroundMusic

- 参数及类型：无
- 返回值及类型：
  - result:[**`Mini.Sound`**](../introduction/componentattr.md#mini-sound) 返回保存的music值，默认数值35443；无World的设置调用不会更新它，直接脚本写入其他类型也会原样返回。该值不能证明已成功播放。
- 该方法的其他说明：返回组件保存的背景音乐标识，不查询当前主玩家实际正在播放的音乐。
- 具体使用案例如下：

```lua
local component = self:GetComponent("PlanetSoundSetting")
if component then
    local result = component:GetBackgroundMusic()
end
```
