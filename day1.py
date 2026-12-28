company_name = "My First B2B SaaS"
customers = 50
monthly_price = 200

monthly_revenue = customers * monthly_price
annual_revenue = monthly_revenue * 12

print(f"Welcome to {company_name}!")
print(f"MRR: ${monthly_revenue:,} | ARR: ${annual_revenue:,}")
