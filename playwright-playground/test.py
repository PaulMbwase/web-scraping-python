from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # IMPORTANT: see what happens
    page = browser.new_page()
    
    page.goto("https://www.centris.ca")

    # wait and accept cookies
    page.wait_for_selector("button")
    page.locator("button:has-text('Accept'), button:has-text('Accepter')").first.click()


    # Go to listings page
    page.goto("https://www.centris.ca/en/properties~for-sale")
    page.wait_for_timeout(3000)  # let it load
    
    # print(page.title())
    assert page.title() == "Residential properties for sale - Centris.ca", "There is a problem in page loading"

    # Extract body text
    assert page.locator("body").inner_text()[:10], "The page was not loaded properly"

    # Try price extraction
    prices = page.locator("[class*='price']").all_text_contents()

    clean_prices = []
    for p in prices: 
        text = p.strip()
        if "$" in text:
            clean_prices.append(text)

    print(f"There are {len(clean_prices)} prices in the list")
    clean_prices = list(set(clean_prices))
    print(clean_prices[:5])

    # Try location extraction 
    locations = page.locator("[class*='address']").all_text_contents()
    
    clean_locations = []
    for raw in locations:
        parts = [p.strip() for p in raw.split('\n') if p.strip()] # Split by newline and strip each piece
        street = parts[0] if len(parts[0]) > 0 else None
        city = parts[1] if len(parts[1]) > 1 else None 
        clean_locations.append(
            {
                'street':street,
                'city':city
            }
        )

    # print(f"There are {len(clean_locations)} locations in the list")
    # print(clean_locations[:5])

    print(page.locator("text=Next").count())
    print(page.locator("text=Suivant").count())
    print(page.locator("a").all_text_contents()[:20])   


    browser.close()

