"""
render_cards.py — 用 Playwright 打开 HTML 并逐个 .card 截图为高清 PNG
用法：
  python render_cards.py --html <html路径> --output-dir <输出目录> --prefix <拼音简写> --count <卡片数量>
输出命名：{拼音简写}_01.png, {拼音简写}_02.png, ...
"""
import asyncio
import argparse
import os
import sys
from playwright.async_api import async_playwright

# Windows GBK console workaround
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


async def render_cards(html_path: str, output_dir: str, prefix: str, count: int):
    os.makedirs(output_dir, exist_ok=True)
    abs_html = os.path.abspath(html_path)
    file_url = "file:///" + abs_html.replace(os.sep, "/")

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1480, "height": 2000})
        await page.goto(file_url, wait_until="networkidle")
        await page.wait_for_selector(".card", timeout=10000)

        cards = await page.query_selector_all(".card")
        actual = min(len(cards), count)

        for i in range(actual):
            card = cards[i]
            filename = f"{prefix}_{str(i+1).zfill(2)}.png"
            filepath = os.path.join(output_dir, filename)

            # 截取单个卡片元素
            await card.screenshot(path=filepath, scale="css", type="png")

            size_kb = os.path.getsize(filepath) / 1024
            print(f"  Card {i+1}: {filename} ({size_kb:.0f} KB)")

        await browser.close()
        print(f"\nDone — {actual} PNGs saved to {output_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="将 HTML 中的 .card 元素截图为独立 PNG")
    parser.add_argument("--html", required=True, help="HTML 文件路径")
    parser.add_argument("--output-dir", required=True, help="PNG 输出目录")
    parser.add_argument("--prefix", required=True, help="拼音简写（用于文件命名）")
    parser.add_argument("--count", type=int, required=True, help="卡片总数")
    args = parser.parse_args()
    asyncio.run(render_cards(args.html, args.output_dir, args.prefix, args.count))
