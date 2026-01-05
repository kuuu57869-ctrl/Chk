import requests
import random

def send(cc, last, username, time_taken, remaining):
    ii = cc[:6]
    cents = random.randint(50, 99)

    bank = "Unknown"
    emj = "🏳️"
    country = "Unknown"

    try:
        r = requests.get(f"https://bins.antipublic.cc/bins/{ii}", timeout=10)
        if r.status_code == 200:
            data = r.json()
            bank = data.get("bank", "Unknown")
            emj = data.get("country_flag", "🏳️")
            country = data.get("country", "Unknown")
        else:
            print("BIN API STATUS:", r.status_code)
    except Exception as e:
        print("BIN API ERROR:", e)

    msg = (
        "💳 GATEWAY\n"
        "────────────\n"
        f"💸 0.{cents:02d}$\n\n"
        "📌 RESULT\n"
        f"➜ {last}\n\n"
        "💳 CARD\n"
        f"➜ <code>{cc}</code>\n\n"
        "🏦 BIN\n"
        f"➜ {bank} | {country} {emj}\n"
        f"➜ BIN : {ii}\n\n"
        "────────────\n"
        f"👤 @{username} (FREE)\n"
        "➖ Used: 1 Credit\n"
        f"💳 Remaining Credits: {remaining}\n"
        "🤖 @buik100"
    )
    return msg