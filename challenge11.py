import pandas as pd
billing_df = pd.read_excel("clean_clients.xlsx")
contacts_df = pd.read_csv("contacts.csv")
final_df = pd.merge(billing_df, contacts_df, on="company", how="left")
final_df.to_excel("merged_report.xlsx", index=False)
print(final_df)