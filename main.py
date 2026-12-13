import time, requests

TOKEN = "9171756074:AAGQdTipUoB-TbmcwZKyjo1yrRQkDg7qy8g"
CHAT_ID = 8812742254

def manda_messaggio(testo):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": testo})

manda_messaggio("Bot Affari Switch attivo ✅")

while True:
    print("Controllo affari...")
    time.sleep(10)
