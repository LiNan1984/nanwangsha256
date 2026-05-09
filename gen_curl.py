import datetime, hmac, hashlib
from datetime import timezone, timedelta

SIGN_KEY = "d45efba24ce14fcaab07d42306f89fb8"
cst = timezone(timedelta(hours=8))
time_str = datetime.datetime.now(cst).strftime("%Y%m%d%H%M%S")
dt = datetime.datetime.strptime(time_str, "%Y%m%d%H%M%S").replace(tzinfo=cst)
ts = int(dt.timestamp() * 1000)

params = ["keyword", "minPrice", "minPrice", "category", str(ts)]
params.sort(key=str.lower)
raw = "".join(params) + SIGN_KEY
sign = hmac.new(SIGN_KEY.encode(), raw.encode(), hashlib.sha256).hexdigest()

print("curl --request POST \\")
print("  --url http://192.168.0.61:8090/hzlg-o2pcm-platform-category/productlist \\")
print("  --header 'Content-Type: application/json' \\")
print(f"  --header 'sign: {sign}' \\")
print(f"  --header 'time: {ts}' \\")
print("  --data '{\"keyword\":\"火\",\"maxPrice\":null}'")
