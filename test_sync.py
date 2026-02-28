from playwright.sync_api import sync_playwright

def main():
    print("Starting playwright...")
    with sync_playwright() as p:
        print("Launching browser...")
        browser = p.chromium.launch(headless=True)
        print("Creating context...")
        context = browser.new_context()
        page = context.new_page()
        print("Navigating...")
        page.goto("https://example.com")
        print(page.title())
        browser.close()
    print("Done")

if __name__ == "__main__":
    main()
