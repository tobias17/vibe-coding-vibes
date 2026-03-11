from contextlib import asynccontextmanager
from mcp.server.fastmcp import FastMCP, Context
from playwright.async_api import async_playwright

@asynccontextmanager
async def lifespan(server: FastMCP):
    print("\n!!!!!!!!!!!!!\nENTERED LIFESPAN\n!!!!!!!!!!!!!\n")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        await page.goto("https://strudel.cc/")
        await page.title()

        yield { "browser": browser, "page": page }

        await browser.close()

mcp = FastMCP("Strudel", lifespan=lifespan)

@mcp.tool()
async def get_page_title(ctx: Context) -> str:
    """Gets the current page title from the browser."""
    page = ctx.request_context.lifespan_context["page"]
    title = await page.title()
    return f"Current page title: {title}"

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(mcp.streamable_http_app(), host="0.0.0.0", port=8000)
