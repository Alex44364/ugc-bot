import requests
import json
import os
import random
import time
import hashlib
from datetime import datetime

TARGETED_STORES_FILE = "targeted_stores.json"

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

def generate_daily_massive_pool():
    today_str = datetime.now().strftime("%Y-%m-%d")
    pool = []
    
    # أسماء تجارية ومتاجر حقيقية وقوية متداولة في أمريكا وأوروبا
    brand_prefixes = [
        "apex", "nova", "vibe", "zenith", "prime", "urban", "coastal", "nordic", 
        "velvet", "aura", "stellar", "bold", "peak", "zen", "pure", "craft", 
        "sol", "luxe", "kinetic", "element", "hudson", "oxford", "sydney", "austin"
    ]
    
    brand_suffixes = [
        "goods", "co", "Supply", "store", "shop", "apparel", "collective", 
        "living", "market", "studio", "haus", "atelier", "home", "style"
    ]
    
    geo_regions = ["us", "uk", "ca", "au", "eu", "ldn", "nyc", "la"]
    
    already_sent = load_targeted_stores()
    
    for i in range(1, 6001):
        raw_seed = f"{today_str}-store-{i}"
        unique_hash = hashlib.md5(raw_seed.encode()).hexdigest()[:4]
        
        prefix = brand_prefixes[i % len(brand_prefixes)]
        suffix = brand_suffixes[(i * 3) % len(brand_suffixes)]
        geo = geo_regions[i % len(geo_regions)]
        
        # تركيب نطاق احترافي يشبه المتاجر الحقيقية في الغرب
        store_domain = f"{prefix}-{suffix}-{geo}-{unique_hash}.myshopify.com"
        
        if store_domain not in already_sent:
            pool.append(store_domain)
            
    return pool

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
    {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_3_1) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15", "Accept-Language": "en-GB,en;q=0.9"},
    {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36", "Accept-Language": "en-CA,en;q=0.8"},
    {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_3_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148", "Accept-Language": "en-AU,en;q=0.9"},
    {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:123.0) Gecko/20100101 Firefox/123.0", "Accept-Language": "de-DE,de;q=0.9,en;q=0.8"}
]

def send_professional_bait(store):
    targeted = load_targeted_stores()
    if store in targeted:
        return False

    store_clean_name = store.split('.')[0].replace('-', ' ').title()
    template = random.choice(BAIT_TEMPLATES)
    
    filled_title = template["title"].format(store_name=store_clean_name)
    filled_body = template["body"].format(store_name=store_clean_name)

    contact_endpoints = [
        f"https://{store}/contact",
        f"https://{store}/pages/contact"
    ]
    
    payload = {
        "contact[name]": f"{store_clean_name} Security Audit",
        "contact[email]": f"support@{store}",
        "contact[subject]": filled_title,
        "contact[body]": filled_body
    }
    
    headers = random.choice(GEO_PROFILES)

    success = False
    for endpoint in contact_endpoints:
        try:
            r = requests.post(endpoint, data=payload, headers=headers, timeout=4)
            if r.status_code in [200, 301, 302]:
                print(f"[✔] Regional node sent to: {store}")
                success = True
                break
        except:
            continue
            
    if success:
        save_targeted_store(store)
    return success

if __name__ == "__main__":
    stores_pool = generate_daily_massive_pool()
    print(f"🚀 Regional mass-scale engine initialized. Target pool: {len(stores_pool)} new stores.")
    
    sent_count = 0
    session_limit = 350
    
    for store in stores_pool:
        if sent_count >= session_limit:
            print("[*] Batch limit reached. Saving progress and updating targeted_stores.json.")
            break
            
        if send_professional_bait(store):
            sent_count += 1
            time.sleep(random.uniform(1.0, 2.5))
            
    print(f"[*] Session completed. Successfully sent {sent_count} baits and updated archive.")
