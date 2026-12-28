import pandas as pd
df = pd.read_csv("clients.csv")
df["mrr"] = pd.to_numeric(df["mrr"], errors="coerce")
df = df.dropna(subset=["mrr"])
df = df[df["status"] == "active"]
df["arr"] = df["mrr"] * 12
df.to_excel("clean_clients.xlsx", index=False)
print(f"Total Active ARR: ${df['arr'].sum()}")
