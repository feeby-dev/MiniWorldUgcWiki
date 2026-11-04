> 来源：<https://dev-wiki.mini1.cn/ugc-wiki/cmpapis/sound.html>（抓取于 2026-11-04）

# 音效组件接口 `Sound`

**具体函数名及描述如下:**

| 序号 | 函数名 | 函数描述 |
|---|---|---|
| 1 | [PlaySound(...)](#playsound) | 播放声音 |

## PlaySound

- 参数及类型：无
- 返回值及类型：无（未配置 returnType）。
- 该方法的其他说明：先停止对象当前声音，再按当前声音资源、音量、循环和2D/3D配置请求重新播放；使用动态播放类型，不受仅玩法开始时的立即播放开关限制。组件缺失时不处理，无返回值，不确认资源加载或播放成功。
- 具体使用案例如下：

```lua
local component = self:GetComponent("Sound")
if component then
    component:PlaySound()
end
```
