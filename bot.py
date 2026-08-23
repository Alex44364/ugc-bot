import requests
import json
import os
import random
import time

DATABASE_FILE = "stores_database.txt"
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

# دالة جلب 6000 متجر حقيقي يومياً من القاعدة المحلية الضخمة بدون قيود جوجل وبدون توقف
def get_daily_6000_from_database():
    if not os.path.exists(DATABASE_FILE):
        print(f"[!] Error: {DATABASE_FILE} not found. Create it and put real store domains (one per line).")
        return []
    
    already_sent = load_targeted_stores()
    
    with open(DATABASE_FILE, "r") as f:
        all_stores = [line.strip().lower() for line in f if line.strip()]
    
    # تصفية المتاجر اللي سبق وتسيفط ليها
    available_stores = [store for store in all_stores if store not in already_sent]
    
    # انتخاب 6000 متجر حقيقي جديد تماماً لكل نهار
    daily_batch = available_stores[:6000]
    return daily_batch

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
    {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36", "Accept-Language": "en-CA,en;q=0.8"}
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
                print(f"[✔] Real store successfully reached: {store}")
                success = True
                break
        except:
            continue
            
    if success:
        save_targeted_store(store)
    return success

if __name__ == "__main__":
    print("🚀 Execution Engine Locked: Target 6000 Real Stores Daily...")
    daily_stores = get_daily_6000_from_database()
    print(f"[*] Today's batch loaded: {len(daily_stores)} real stores ready.")
    
    sent_count = 0
    for store in daily_stores:
        if send_professional_bait(store):
            sent_count += 1
            time.sleep(random.uniform(0.4, 1.0))
            
    print(f"[*] Mission accomplished. Successfully dispatched baits to {sent_count} real stores today.")
