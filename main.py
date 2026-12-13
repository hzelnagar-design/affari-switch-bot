import time, requests

TOKEN = "9171756074:AAGQdTipUoB-TbmcwZKyjo1yrRQkDg7qy8g"
CHAT_ID = 8812742254

def manda(testo):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": testo})

visti = set()
manda("Bot Affari Switch attivo ✅\nControllo Vinted ogni 10 min per Switch < 200€")

while True:
    try:
        print("Controllo Vinted...")
        headers = {"User-Agent": "Mozilla/5.0"}
        url = "https://www.vinted.it/api/v2/catalog/items?search_text=nintendo%20switch&price_from=0&price_to=200&order=newest_first&per_page=20"
        r = requests.get(url, headers=headers, timeout=20)
        items = r.json().get("items", [])
        for it in items:
            id_item = it.get("id")
            if id_item in visti:
                continue
            visti.add(id_item)
            titolo = it.get("title", "Switch")
            prezzo = it.get("price", {}).get("amount", "?")
            link = it.get("url", "")
            manda(f"🔥 AFFARE SWITCH\n{titolo}\nPrezzo: {prezzo}€\n{link}")
        print(f"Trovati {len(items)} annunci")
    except Exception as e:
        print(f"Errore: {e}")
    time.sleep(600)
