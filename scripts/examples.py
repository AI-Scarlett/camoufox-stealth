"""
Camoufox 隐身爬虫示例
"""
import asyncio
import random
from camoufox.asyncio import AsyncCamoufox


async def human_behavior(page):
    """拟人行为模拟"""
    # 随机滚动
    for _ in range(random.randint(3, 8)):
        await page.evaluate(f"window.scrollBy(0, {random.randint(100, 500)})")
        await asyncio.sleep(random.uniform(0.5, 2.0))
    
    # 随机鼠标移动
    await page.evaluate(f"""
        (() => {{
            const event = new MouseEvent('mousemove', {{
                bubbles: true,
                clientX: {random.randint(100, 800)},
                clientY: {random.randint(100, 600)}
            }});
            document.dispatchEvent(event);
        }})()
    """)


async def scrape_wechat(url: str):
    """微信文章抓取"""
    async with AsyncCamoufox(playwright=False, headless=False) as browser:
        page = await browser.new_page()
        
        # 添加反检测脚本
        await page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
        """)
        
        await page.goto(url)
        await asyncio.sleep(2)
        
        title = await page.title()
        content = await page.evaluate("""
            document.querySelector('#js_content')?.innerText || ''
        """)
        
        return {"title": title, "content": content[:1000]}


async def main():
    # 示例：抓取微信文章
    # result = await scrape_wechat("https://mp.weixin.qq.com/s/xxx")
    # print(result)
    pass


if __name__ == "__main__":
    asyncio.run(main())