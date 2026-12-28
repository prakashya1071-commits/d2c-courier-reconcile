import csv
import requests
class Client:
    def __init__(self, company, usd_mrr, status):
        self.company = company
        self.usd_mrr = usd_mrr
        self.status = status
    def get_inr_arr(self, rate):
        return round(self.usd_mrr * 12 * rate, 2)
inr_rate = 85.0
try: 
    response = requests.get("https://" + "open.er-api.com" + "/v6/latest/USD")
    if response.status_code == 200:
        inr_rate = response.json()["rates"]["INR"]
except Exception:
    print(f"Using fallback exchange rate")
active_clients = []
with open("clients.csv", mode = "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            mrr = int(row["mrr"])
            if row["status"] == "active":
                 active_clients.append(Client(row["company"], mrr, row["status"]))
        except ValueError:
           print(f"Skipped invalid row: {row['company']}")
headers = ["company", "usd_mrr", "inr_arr"]
with open("executive_report.csv", mode = "w", newline="") as out_file:
    writer = csv.DictWriter(out_file, fieldnames=headers) 
    writer.writeheader()
    total_inr_arr = 0
    for c in active_clients:
        arr = c.get_inr_arr(inr_rate)
        total_inr_arr += arr 
        writer.writerow({"company": c.company, "usd_mrr": c.usd_mrr, "inr_arr": arr})
print(f"Total Active ARR: ₹{round(total_inr_arr, 2)}")