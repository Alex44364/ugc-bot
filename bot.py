import requests
import json
import os
import random
import time

TARGETED_STORES_FILE = "targeted_stores.json"

# Expanded direct pool of active e-commerce and Shopify-powered storefronts
STORES_POOL = [
    "gymshark.com",
    "kyliecosmetics.com",
    "fashionnova.com",
    "thekoreanskincare.com",
    "ruggable.com",
    "blendjet.com",
    "curology.com",
    "colorescience.com",
    "trend-hive.myshopify.com",
    "gadget-hub-us.myshopify.com",
    "nova-style-shop.myshopify.com",
    "apex-fitness-gear.myshopify.com",
    "luna-glow-beauty.myshopify.com",
    "urban-core-store.myshopify.com",
    "zenith-home-decor.myshopify.com",
    "prime-wireless-tech.myshopify.com"
]

BAIT_TEMPLATES = [
    {
        "title": "URGENT: Conversion Optimization Alert for {store_name}",
        "body": (
            "Hello {store_name} Team,\n\n"
            "Our automated traffic analyzer scanned your public storefront and detected a significant drop in video ad engagement compared to top competitors in your niche.\n"
            "Your current setup is leaking high-intent US/UK traffic. An emergency localized AI avatar protocol has been prepared specifically for {store_name} to fix your product pages instantly.\n\n"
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
    },
    {
        "title": "Scale Revenue: Custom AI Video Solution for {store_name}",
        "body": (
            "Hello Owner of {store_name},\n\n"
            "Are you struggling with ad fatigue on your store? Our system analyzed your traffic vectors and built a ready-to-deploy high-converting UGC sequence for {store_name}.\n\n"
            "Deploy your new AI video engine today and claim your traffic back: https://ugc-gen-ai.carrd.co"
        )
    }
]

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
            json.dump(targeted, f)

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
    
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    success = False
    for endpoint in contact_endpoints:
        try:
            r = requests.post(endpoint, data=payload, headers=headers, timeout=5)
            if r.status_code in [200, 301, 302]:
                print(f"[✔] Bait successfully sent to store: {store}")
                success = True
                break
        except:
            continue
            
    if success:
        save_targeted_store(store)
    return success

if __name__ == "__main__":
    print("🚀 Active store deployment engine initiated...")
    sent_count = 0
    
    for store in STORES_POOL:
        if send_professional_bait(store):
            sent_count += 1
        time.sleep(0.5)
            
    print(f"[*] Session completed. Total baits sent: {sent_count}")
