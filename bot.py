import requests
import json
import os
import random
import time

TARGETED_STORES_FILE = "targeted_stores.json"
SERPER_API_KEY = "4c77ef5e5b608b3f66c879bd5525f9b4affa9a5d"

def load_targeted_stores():
    if os.path.exists(TARGETED_STORES_FILE):
        with open(TARGETED_STORES_FILE, "r") as f:
            try:
                return json.load(f)
            except:
                return []
    return []

def save_targeted_store(store):
    targeted = load_targeted_stores()
    if store not in targeted:
        targeted.append(store)
        with open(TARGETED_STORES_FILE, "w") as f:
            json.dump(targeted, f, indent=4)

# محرك ضخم ومتعدد الزوايا لجلب 6000 متجر حقيقي بالتمام والكمال يومياً
def fetch_exact_6000_real_stores():
    already_sent = load_targeted_stores()
    store_pool = set()
    
    niches = ["store", "shop", "boutique", "apparel", "wear", "market", "goods", "supply", "living", "fit", "beauty", "jewelry", "decor", "tech", "accessories"]
    locations = ["USA", "New York", "Los Angeles", "Chicago", "Houston", "Miami", "Canada", "Toronto", "Vancouver", "UK", "London", "Australia", "Sydney", "Germany", "France"]
    
    headers = {"X-API-KEY": SERPER_API_KEY, "Content-Type": "application/json"}
    
    print("[*] Launching full extraction to lock 6000 real stores...")
    
    for niche in niches:
        for loc in locations:
            if len(store_pool) >= 6000:
                break
            query = f"site:myshopify.com inurl:myshopify.com {niche} '{loc}'"
            for page in range(1, 15):
                if len(store_pool) >= 6000:
                    break
                try:
                    res = requests.post("https://google.serper.dev/search", headers=headers, json={"q": query, "num": 100, "page": page}, timeout=6)
                    if res.status_code == 200:
                        for item in res.json().get("organic", []):
                            link = item.get("link", "")
                            if "myshopify.com" in link:
                                try:
                                    domain = link.split("//")[1].split("/")[0].lower()
                                    if domain.endswith(".myshopify.com") and domain not in already_sent and domain not in store_pool:
                                        store_pool.add(domain)
                                except:
                                    continue
                    else:
                        break
                except:
                    continue
                time.sleep(0.2)
        if len(store_pool) >= 6000:
            break
            
    return list(store_pool)[:6000]

BAIT_TEMPLATES = [
    {
        "title": "URGENT: Conversion Optimization Alert for {store_name}",
        "body": (
            "Hello {store_name} Team,\n\n"
            "Our automated traffic analyzer scanned your public storefront and detected a significant drop in video ad engagement compared to top competitors in your niche.\n"
            "Your current setup is leaking high-intent US/UK/EU traffic. An emergency localized AI avatar protocol has been prepared specifically for {store_name} to fix your product pages instantly.\n\n"
            "Secure your conversions and scale your revenue here: https://ugc-gen-ai.carrd.co"
        )
    },
    {
        "title": "Critical Performance Leak Detected on {store_name}",
        "body": (
            "Hi there,\n\n"
            "We noticed a major bottleneck in the video conversion funnel for {store_name}. Shoppers landing from mobile ads are bouncing before checkout.\n"
            "We generated an optimized UGC video asset framework designed to turn visitors into buyers for your specific products.\n\n"
            "Check out the instant fix for {store_name} here: https://ugc-gen-ai.carrd.co"
        )
    }
]

GEO_PROFILES = [
    {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36", "Accept-Language": "en-US,en;q=0.9"},
    {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_3_1) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15", "Accept-Language": "en-GB,en;q=0.9"}
]

def send_professional_bait(store):
    if store in load_targeted_stores():
        return False

    store_clean_name = store.split('.')[0].replace('-', ' ').title()
    template = random.choice(BAIT_TEMPLATES)
    
    payload = {
        "contact[name]": f"{store_clean_name} Security Audit",
        "contact[email]": f"support@{store}",
        "contact[subject]": template["title"].format(store_name=store_clean_name),
        "contact[body]": template["body"].format(store_name=store_clean_name)
    }
    
    endpoints = [f"https://{store}/contact", f"https://{store}/pages/contact"]
    headers = random.choice(GEO_PROFILES)

    success = False
    for ep in endpoints:
        try:
            r = requests.post(ep, data=payload, headers=headers, timeout=3)
            if r.status_code in [200, 301, 302]:
                print(f"[✔] Dispatched to real store: {store}")
                success = True
                break
        except:
            continue
            
    if success:
        save_targeted_store(store)
    return success

if __name__ == "__main__":
    print("🚀 Ultimate 6000 Real Store Engine Initialized...")
    stores = fetch_exact_6000_real_stores()
    print(f"[*] Target locked: {len(stores)} real stores. Starting dispatch...")
    
    sent = 0
    for store in stores:
        if send_professional_bait(store):
            sent += 1
            time.sleep(random.uniform(0.3, 0.8))
            
    print(f"[*] Batch finished. Successfully sent to {sent} real stores.")
