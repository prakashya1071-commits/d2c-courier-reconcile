import requests
usd_mrr = 2000
url = "https://" + "open.er-api.com" + "/v6/latest/USD"
try:
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        inr_rate = data["rates"]["INR"]
        inr_mrr = usd_mrr * inr_rate
        print(f"₹{inr_rate} and ₹{round(inr_mrr, 2)}")
    else:
        print(f"API Error: {response.status_code}")
except Exception as error:
    print(f"Connection failed: {error}")
