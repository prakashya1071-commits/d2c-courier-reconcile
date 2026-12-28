import csv
clean_records = []
with open("clients.csv", mode = "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            mrr = int(row["mrr"])
            if row["status"] == "active":
                if mrr>= 1000:
                    tier = "VIP"
                else:
                    tier = "Standard"
                clean_records.append({"company": row["company"], "mrr": mrr, "tier": tier})
        except ValueError:
            print(f"Skipped invalid row: {row['company']}")
headers = ["company", "mrr", "tier"]
with open("clean_clients.csv", mode = "w", newline = "") as out_file:
    writer = csv.DictWriter(out_file, fieldnames=headers) 
    writer.writeheader()
    for record in clean_records:
        writer.writerow(record)

print(f"Exported {len(clean_records)} clean rows to clean_clients.csv")