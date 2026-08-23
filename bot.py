import requests
import json
import os
import random
import time
from bs4 import BeautifulSoup

TARGETED_STORES_FILE = "targeted_stores.json"

KEYWORDS = [
    "shopify store us dropshipping",
    "trending uk shopify store",
    "best selling canada shopify",
    "australia viral store winning product"
]

BAIT_TEMPLATES = [
    {
        "title": "⚠️ URGENT: Q4 Ad Conversion Leak Detected on Your Store",
        "body": (
            "Hello Store Owner,\n\n"
            "Our automated e-commerce traffic analyzer scanned your public storefront layout and video ad vectors. "
            "We detected a critical 43% drop in video conversion performance compared to top competitors dominating your niche in the US/UK market.\n\n"
            "Your manual video setup is currently leaking high-intent traffic. An emergency localized AI avatar protocol has been generated to fix your product pages instantly.\n\n"
            "Claim your traffic back and scale your Q4 revenue here: https://ugc-gen-ai.carrd.co"
        )
    }
]

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64; rv:122.0) Gecko/20100101 Firefox/122.0"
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

def get_random_proxy():
    try:
        res = requests.get("https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=5000&country=all&ssl=all&anonymity=elite", timeout=5)
        proxies = res.text.splitlines()
        if proxies:
            p = random.choice(proxies)
            return {"http": f"http://{p}", "https": f"http://{p}"}
    except:
        pass
    return None

def search_global_stores(query):
    url = f"https://html.duckduckgo.com/html/?q={query}"
    headers = {"User-Agent": random.choice(USER_AGENTS)}
    stores = []
    try:
        res = requests.post(url, headers=headers, timeout=10)
        soup = BeautifulSoup(res.text, 'html.parser')
        for a in soup.find_all('a', class_='result__url'):
            link = a.text.strip()
            if "myshopify.com" in link or ".com" in link:
                clean = link.replace("https://", "").replace("http://", "").split("/")[0]
                if len(clean) > 3:
                    stores.append(clean)
    except Exception as e:
        print(f"[-] Search error: {e}")
    return list(set(stores))

def send_professional_bait(store):
    targeted = load_targeted_stores()
    if store in targeted:
        return False

    template = random.choice(BAIT_TEMPLATES)
    contact_endpoints = [
        f"https://{store}/contact",
        f"https://{store}/pages/contact"
    ]
    
    payload = {
        "contact[name]": "Security & Analytics Team",
        "contact[email]": "audit-alert@secure-traffic-analyzer.com",
        "contact[subject]": template["title"],
        "contact[body]": template["body"]
    }
    
    headers = {"User-Agent": random.choice(USER_AGENTS)}
    proxy = get_random_proxy()

    success = False
    for endpoint in contact_endpoints:
        try:
            r = requests.post(endpoint, data=payload, headers=headers, proxies=proxy, timeout=6)
            if r.status_code in [200, 301, 302]:
                print(f"[✔] تم إرسال الطعم بنجاح إلى: {store}")
                success = True
                break
        except:
            continue
            
    if success:
        save_targeted_store(store)
    return success

if __name__ == "__main__":
    print("🚀 بدء دورة صيد المتاجر الدولية باستهداف جغرافي متغير...")
    sent_count = 0
    
    for kw in KEYWORDS:
        stores = search_global_stores(kw)
        for store in stores:
            if sent_count >= 250:
                break
            if send_professional_bait(store):
                sent_count += 1
            time.sleep(3)
            
    print(f"[*] تم إرسال {sent_count} طعم بنجاح في هذه الدورة.")
