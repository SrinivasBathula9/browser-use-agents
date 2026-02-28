import asyncio
from browser_use import Browser

async def main():
    print("Starting browser...")
    browser = Browser(headless=True)
    print("Browser instantiated. Attempting to get context...")
    context = await browser.new_context()
    print("Context obtained! Closing...")
    await browser.stop()
    print("Done.")

if __name__ == "__main__":
    asyncio.run(main())
