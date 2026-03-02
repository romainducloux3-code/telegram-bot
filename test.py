import requests, schedule, time

TOKEN = "8646680029:AAGr8dFB7d1eMUtr_Ax3YPFvS9uOu2E3IV0"
CHAT_ID = 1496489438

def send_rate():
    r = requests.get("https://open.er-api.com/v6/latest/EUR")
    rate = r.json()["rates"]["USD"]
    requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                 params={"chat_id": CHAT_ID, "text": f"EUR/USD : {rate}"})

send_rate()

schedule.every(30).minutes.do(send_rate)

while True:
    schedule.run_pending()
    time.sleep(1)

