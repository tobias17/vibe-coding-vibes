import asyncio
from mcp.server.fastmcp import FastMCP
from playwright.async_api import async_playwright
import uvicorn

_pw = None
_browser = None
_page = None

mcp = FastMCP("Strudel")

@mcp.tool()
async def play_strudel(code: str) -> str:
    """Injects Strudel code into the REPL and plays it.

    Args:
        code: The Strudel/TidalCycles JavaScript code to run, e.g. '$: s("bd hh sd hh")'
    """
    await _page.click(".cm-content")
    await _page.keyboard.press("Control+a")
    await _page.keyboard.type(code)
    await _page.click("button[title='update']")
    return f"Playing: {code}"

async def main():
    global _pw, _browser, _page

    _pw = await async_playwright().start()
    _browser = await _pw.chromium.launch(headless=False)
    _page = await _browser.new_page(no_viewport=True)
    await _page.goto("https://strudel.cc/")

    config = uvicorn.Config(mcp.streamable_http_app(), host="0.0.0.0", port=8000)
    server = uvicorn.Server(config)
    await server.serve()

    await _browser.close()
    await _pw.stop()

if __name__ == "__main__":
    asyncio.run(main())
