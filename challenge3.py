payments = [150, 800, 99, 1200, 300, 600]
total_mrr = 0 
vip_count = 0
for payment in payments:
    total_mrr = total_mrr + payment
    if payment >= 500:
        print(f"VIP Invoice: ${payment}") 
        vip_count = vip_count + 1
print(f"${total_mrr} and {vip_count}") 
