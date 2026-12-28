import csv
total_active_mrr = 0
skipped_rows = 0
with open("clients.csv", mode= "r") as file:
    reader = csv.DictReader(file) 
    for row in reader:
        try: 
            mrr = int(row["mrr"]) 
            if row["status"] == "active":
                total_active_mrr = total_active_mrr + mrr
        except ValueError: 
            print(f"Skipping bad row: {row['company']}")
            skipped_rows = skipped_rows + 1

print(f"${total_active_mrr} and {skipped_rows}")
