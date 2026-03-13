---
name: camoufox-stealth
description: |
  Camoufox + Nodriver 隐身爬虫技术栈。使用 AsyncCamoufox 实现浏览器指纹伪装、
  绕过自动化检测、WebDriver 隔离、TLS 协议级伪装。适用于需要高隐身的爬虫场景，
  如微信文章抓取、社交媒体数据采集等。触发条件：(1) 用户需要绕过反爬虫检测 (2) 
  需要浏览器指纹伪装 (3) 需要自动化检测绕过 (4) 涉及微信/社交媒体爬虫
---

# Camoufox 隐身爬虫

## 快速开始

```python
import asyncio
from camoufox.asyncio import AsyncCamoufox

async def main():
    async with AsyncCamoufox(playwright: False) as browser:
        page = await browser.new_page()
        await page.goto("https://example.com")
        # 你的爬虫逻辑

asyncio.run(main())
```

## 核心能力

### 1. 指纹平衡与随机化

Camoufox 自动生成真实浏览器指纹：
- HTML5 Canvas 指纹
- AudioContext 指纹
- WebGL 厂商信息
- Screen 分辨率
- Timezone / Language

```python
# 每次启动都是独立指纹
async with AsyncCamoufox(playwright=False, fingerprint="random") as browser:
    # 自动随机化所有指纹参数
```

### 2. 非 WebDriver 控制

Nodriver 绕过 `window.navigator.webdriver` 检测：
- 不使用标准 CDP 握手
- 无自动化标记
- 模拟真实用户行为

```python
from nodriver import start

browser = await start()
# 无 webdriver 标志
```

### 3. TLS 协议级伪装

配置 TLS 加密套件匹配目标浏览器：

```python
# Windows/Chrome 指纹
async with AsyncCamoufox(
    os="windows",
    browser="chrome",
    tls_fingerprint="chrome"
) as browser:
    pass

# macOS/Firefox 指纹
async with AsyncCamoufox(
    os="macos", 
    browser="firefox",
    tls_fingerprint="firefox"
) as browser:
    pass
```

### 4. 异步拟人行为

```python
import asyncio
import random

async def human_scroll(page):
    """模拟真实滚动行为"""
    for _ in range(random.randint(3, 8)):
        await page.evaluate(f"window.scrollBy(0, {random.randint(100, 500)})")
        await asyncio.sleep(random.uniform(0.5, 2.0))

async def human_click(page, selector):
    """模拟真实点击"""
    await page.hover(selector)
    await asyncio.sleep(random.uniform(0.1, 0.5))
    await page.click(selector)
```

## 组件清单

| 组件 | 版本 | 职责 |
|------|------|------|
| Camoufox | 0.4.11 | 隐身大脑 - 防指纹浏览器内核 |
| Nodriver | 0.48.1 | 操控手 - 高性能异步控制 |
| Browserforge | 最新 | 指纹数据库 |
| Playwright | 1.49.1+ | 基础运行环境 |

## 实战示例

### 微信文章抓取

```python
import asyncio
from camoufox.asyncio import AsyncCamoufox

async def scrape_wechat_article(url: str):
    async with AsyncCamoufox(playwright=False, headless=False) as browser:
        page = await browser.new_page()
        
        # 设置真实 User-Agent
        await page.set_extra_http_headers({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        })
        
        await page.goto(url)
        await asyncio.sleep(2)  # 等待渲染
        
        # 获取标题和内容
        title = await page.title()
        content = await page.evaluate("""
            document.querySelector('#js_content')?.innerText || ''
        """)
        
        return {"title": title, "content": content}

asyncio.run(scrape_wechat_article("https://mp.weixin.qq.com/s/xxx"))
```

### 社交媒体登录

```python
import asyncio
from nodriver import start

async def login_social():
    browser = await start(headless=False)
    page = await browser.get("https://login.example.com")
    
    # 模拟输入
    await page.query_selector("#username").send_keys("your_email")
    await page.query_selector("#password").send_keys("your_password")
    
    # 随机延迟模拟人类
    await asyncio.sleep(random.uniform(0.5, 1.5))
    await page.query_selector("button[type='submit']").click()
```

## 配置选项

### 常用参数

```python
AsyncCamoufox(
    playwright=False,      # 必须 False，使用 Nodriver
    headless=False,        # 是否无头
    os="windows",          # 操作系统: windows/macos/linux
    browser="chrome",      # 浏览器: chrome/firefox
    lang="zh-CN",          # 语言
    timezone="Asia/Shanghai",  # 时区
    geo={"latitude": 31.2, "longitude": 121.5},  # 地理位置
    fingerprint="random",  # 指纹策略: random/balanced/strict
    proxy="http://proxy:port"  # 可选代理
)
```

### 反检测强化

```python
# 禁用自动化控制
await page.add_init_script("""
    Object.defineProperty(navigator, 'webdriver', {
        get: () => undefined
    });
""")

# 模拟真实插件
await page.add_init_script("""
    Object.defineProperty(navigator, 'plugins', {
        get: () => [1, 2, 3, 4, 5]
    });
""")
```

## 故障排查

### 检测失败

如果仍被检测，尝试：
1. 切换 `os` 和 `browser` 组合
2. 启用 `headless=False` 观察行为
3. 增加行为延迟

### TLS 指纹不匹配

```python
# 强制特定 TLS 指纹
async with AsyncCamoufox(tls_fingerprint="chrome_120") as browser:
    pass
```

## 参考资料

- [Camoufox GitHub](https://github.com/alex000000/camoufox)
- [Nodriver 文档](https://github.com/ultrafunkamsterdam/nodriver)
- 详细指纹配置见 [references/fingerprint.md](references/fingerprint.md)