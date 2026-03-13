# 浏览器指纹配置指南

## 指纹类型

### Canvas 指纹
- 自动随机化
- 可通过 `canvas_noise` 参数控制

### WebGL 指纹
- 渲染器字符串
- 供应商信息

### AudioContext 指纹
- 音频处理指纹

## 预设组合

| 预设 | OS | Browser | TLS | 适用场景 |
|------|-----|---------|-----|----------|
| windows-chrome | Windows | Chrome | chrome_120 | 通用 |
| macos-firefox | macOS | Firefox | firefox | 社媒 |
| linux-chrome | Linux | Chrome | chrome_120 | Linux 服务器 |

## 高级配置

```python
# 自定义指纹
async with AsyncCamoufox(
    custom_fingerprint={
        "canvas": "random",
        "webgl": {"vendor": "Intel Inc.", "renderer": "Intel Iris OpenGL"},
        "audio": "default"
    }
) as browser:
    pass
```