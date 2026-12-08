import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for page_name, w in [(n, w) for n in sys.argv[2].split(',') for w in map(int, sys.argv[3].split(','))]:
            pg = await b.new_page(viewport={'width': w, 'height': 900})
            msgs=[]; pg.on('console', lambda m: msgs.append(m.text)); pg.on('pageerror', lambda e: msgs.append(str(e)))
            await pg.goto(f'file://{sys.argv[1]}/{page_name}')
            await pg.wait_for_timeout(4000)
            await pg.screenshot(path=f'/tmp/shot-{page_name}-{w}.png', full_page=True)
            print(page_name, w, msgs[:5])
        await b.close()
asyncio.run(main())
