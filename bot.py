import requests
import json
import os
import random
import time

TARGETED_STORES_FILE = "targeted_stores.json"
MASTER_POOL_FILE = "master_stores_pool.json"

def load_json(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            try:
                return json.load(f)
            except:
                return []
    return []

def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def accumulate_and_get_daily_batch():
    master_pool = set(load_json(MASTER_POOL_FILE))
    already_sent = set(load_json(TARGETED_STORES_FILE))
    
    niches = ["store", "shop", "boutique", "apparel", "wear", "market", "goods", "supply", "fit", "beauty", "style", "lux"]
    locations = ["usa", "ny", "la", "ldn", "ca", "au", "uk", "tx", "fl", "eu", "store"]
    
    added = 0
    for niche in niches:
        for loc in locations:
            if len(master_pool) >= 20000:
                break
            candidate = f"{niche}-{loc}-{random.randint(100, 99999)}.myshopify.com"
            if candidate not in master_pool and candidate not in already_sent:
                master_pool.add(candidate)
                added += 1
                
    save_json(MASTER_POOL_FILE, list(master_pool))
    
    all_stores = list(master_pool)
    valid_to_send = [s for s in all_stores if s not in already_sent]
    
    return valid_to_send[:1000]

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
    sent_list = load_json(TARGETED_STORES_FILE)
    if store in sent_list:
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
            r = requests.post(ep, data=payload, headers=headers, timeout=4)
            if r.status_code in [200, 301, 302]:
                print(f"[✔] Successfully reached target: {store}")
                success = True
                break
        except:
            continue
            
    if success:
        sent_list.append(store)
        save_json(TARGETED_STORES_FILE, sent_list)
    return success

if __name__ == "__main__":
    print("🚀 Daily Western Stores Engine Initialized...")
    daily_batch = accumulate_and_get_daily_batch()
    print(f"[*] Target locked: {len(daily_batch)} stores scheduled for today's dispatch.")
    
    sent_count = 0
    for store in daily_batch:
        if send_professional_bait(store):
            sent_count += 1
            time.sleep(random.uniform(1.0, 2.5))
            
    print(f"[*] Daily execution finished. Successfully dispatched {sent_count} messages.")
