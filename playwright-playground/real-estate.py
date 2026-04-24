from playwright.sync_api import sync_playwright

BASE_URL = "https://www.centris.ca"

def safe_text(locator):
    return locator.first.text_content().strip() if locator.count() > 0 else None

def safe_attr(locator, attr):
    return locator.first.get_attribute(attr) if locator.count() > 0 else None

def clean_text(text):
    return " ".join(text.split()) if text else None

def clean_address(address):
    parts = [p.strip() for p in address.split('\n') if p.strip()]
    street = parts[0] if len(parts[0])>0 else None 
    city = parts[1] if len(parts[1]) > 1 else None 
    return {'street':street, 'city':city}

def extract_detail(page, label_fr, label_en):
    """Try to extract value near a label (FR/EN fallback)"""
    for label in [label_en, label_fr]:
        loc = page.locator(f"text={label}")
        if loc.count() > 0:
            try:
                return clean_text(loc.first.locator("xpath=..").inner_text())
            except:
                pass
    return None


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # IMPORTANT: see what happens
    page = browser.new_page()
    
    page.goto(f"{BASE_URL}")

    # wait and accept cookies
    page.wait_for_selector("button")
    page.locator("button:has-text('Accept'), button:has-text('Accepter')").first.click()


    # Go to listings page
    page.goto(f"{BASE_URL}/en/properties~for-sale")
    page.wait_for_timeout(4000)  # let it load
    
    # print(page.title())
    assert page.title() == "Residential properties for sale - Centris.ca", "There is a problem in page loading"

    data = []

    for page_num in range(3):
        print(f"\nScraping page {page_num + 1}")

        page.wait_for_selector("[class*='property-thumbnail-item']")
        
        # Extract body text
        assert page.locator("body").inner_text()[:10], "The page was not loaded properly"

        # Listings extraction 
        listings = page.locator("[class*='property-thumbnail-item']")
        count = listings.count()

        print(f'Listings found: {count}')


        for i in range(count): 
            item = listings.nth(i)
            
            category = safe_text(item.locator("[class*='category']"))
            price = safe_text(item.locator("[class*='price']"))
            address = clean_address(safe_text(item.locator("[class*='address']")))
            bedroom = safe_text(item.locator("[class*='cac']"))
            bathroom = safe_text(item.locator("[class*='sdb']"))
            property_url = safe_attr(item.locator("a"), "href")  # safer
            property_id = property_url.split('/')[-1] if property_url else None # From the original website
            
            if price and "$" not in price:
                price = None

            data.append({
                'property_id': property_id,
                'category': category,
                'price': price,
                'street': address['street'],
                'city': address['city'],
                'bedroom': bedroom,
                'bathroom': bathroom,
                'property_url': BASE_URL + property_url if property_url else None 
            })

        # ----------------------------
        # PAGINATION
        # ----------------------------
        next_button = page.locator("li.next a")
        if next_button.count() == 0:
            print("No more pages.")
            break

        next_button.first.click()
        page.wait_for_timeout(3000)

        print(f"\nTotal listings collected: {len(data)}")

        


    # ----------------------------
    # DETAIL PAGE ENRICHMENT
    # ----------------------------
    enriched = {}

    for item in data:
        cid = item["property_id"]
        url = item["property_url"]

        if not cid or not url:
            continue

        print(f"Enriching {cid}")

        page.goto(url)
        page.wait_for_timeout(3000)

        # Core details
        sqft = extract_detail(page, "Superficie habitable", "Living area")
        year = extract_detail(page, "Année de construction", "Year built")
        broker = extract_detail(page, "Courtier", "Real estate broker")
        rooms = extract_detail(page, "Pièces", "Rooms")

        # Extra features (may or may not exist)
        garage = extract_detail(page, "Garage", "Garage")
        pool = extract_detail(page, "Piscine", "Pool")

        # fallback for anything else
        extra = clean_text(page.locator("body").inner_text()[:2000])

        enriched[cid] = {
            "sqft": sqft,
            "year_built": year,
            "broker": broker,
            "rooms": rooms,
            "garage": garage,
            "pool": pool,
            "extra_snippet": extra
        }

    # ----------------------------
    # MERGE (like database JOIN)
    # ----------------------------
    final_dataset = []

    for item in data:
        cid = item["property_id"]
        details = enriched.get(cid, {})

        final_dataset.append({
            **item,
            **details
        })

    # ----------------------------
    # OUTPUT SAMPLE
    # ----------------------------
    print("\nSample output:")
    print(final_dataset[:2])

    #     # Going to the next page
    #     pager = page.locator("#divPagerBottom")

    #     next_button = pager.locator("li.next a")

    #     if next_button.count() == 0:
    #         print("No more pages")
    #         break

    #     next_button.click()
    #     page.wait_for_timeout(5000)
    
    # print(f"Total collected {len(data)}")

    # # Improving duplication 

    # unique_data = {}

    # for item in data:
    #     unique_data[item['property_id']] = item 

    # clean_data = list(unique_data.values())

    # print(f"Total of cleaned data {len(clean_data)}")

    # 

    # Testing property details

    # subset = data[:2]

    # for item in subset:
    #     page.goto(item["property_url"])
    #     page.wait_for_timeout(4000)
        
    #     print(page.title())


    browser.close()

