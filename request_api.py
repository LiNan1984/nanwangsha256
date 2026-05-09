import datetime
import hmac
import hashlib
import requests
from datetime import timezone, timedelta

SIGN_KEY = "d45efba24ce14fcaab07d42306f89fb8"
API_URL = "http://192.168.0.61:8090/hzlg-o2pcm-platform-category/productlist"


def generate_sign():
    cst = timezone(timedelta(hours=8))
    time_str = datetime.datetime.now(cst).strftime('%Y%m%d%H%M%S')
    dt = datetime.datetime.strptime(time_str, "%Y%m%d%H%M%S").replace(tzinfo=cst)
    unix_timestamp_ms = int(dt.timestamp() * 1000)

    params_list = ["keyword", "minPrice", "minPrice", "category", str(unix_timestamp_ms)]
    params_list.sort(key=str.lower)

    raw = "".join(params_list) + SIGN_KEY
    sign = hmac.new(SIGN_KEY.encode("utf-8"), raw.encode("utf-8"), hashlib.sha256).hexdigest()

    return sign, unix_timestamp_ms


def main():
    sign, timestamp = generate_sign()
    print(f"sign: {sign}")
    print(f"time: {timestamp}")

    headers = {
        "Content-Type": "application/json",
        "sign": sign,
        "time": str(timestamp),
    }
    body = {"keyword": "火", "maxPrice": None}

    resp = requests.post(API_URL, json=body, headers=headers)
    print(f"status: {resp.status_code}")
    print(resp.json())


if __name__ == "__main__":
    main()
