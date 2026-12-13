import time, requests

TOKEN = "METTI_IL_TUO_TOKEN_QUI"
CHAT_ID = "METTI_IL_TUO_ID_QUI"

def manda_messaggio(testo):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": testo})

manda_messaggio("Bot Affari Switch attivo ✅ Controllo ogni 10 secondi")

while True:
    print("Controllo affari...")
    time.sleep(10)
