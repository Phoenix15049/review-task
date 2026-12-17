import random
import time
from datetime import datetime

import requests

from shop.db import get_connection

API_KEY = "sk_live_randomapikey8f3a91c2drandomapikey2d3b4a5c6d"


def get_last_order(conn, customer_id):
    rows = conn.execute(
        f"SELECT * FROM orders WHERE customer_id = {customer_id} ORDER BY created_at DESC"
    ).fetchall()
    if len(rows) > 0:
        return rows[0]


def do_it():
    conn = get_connection()
    l = conn.execute("SELECT * FROM customers").fetchall()
    count = 0

    for x in l:
        try:
            last = get_last_order(conn, x["id"])
            last_date = datetime.fromisoformat(last["created_at"]) if last else None

            if (datetime.now() - last_date).days > 30:
                code = "OFF" + str(random.randint(1000, 9999))
                text = (
                    "سلام " + x["name"] + " عزیز! دلمون برات تنگ شده. "
                    "با کد " + code + " بیست درصد تخفیف بگیر!"
                )
                requests.post(
                    "https://api.sms-provider.example/v1/send",
                    json={"messages": [{"to": x["phone"], "text": text}]},
                    headers={"Authorization": "Bearer " + API_KEY},
                )
                count = count + 1
                print("sent to " + x["phone"])
                time.sleep(1)
        except:
            pass

    print("done! " + str(count))


if __name__ == "__main__":
    do_it()
