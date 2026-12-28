def calculate_net_revenue(gross_mrr, refund_amount):
    gross_mrr = gross_mrr - refund_amount 
    return gross_mrr
january_net = calculate_net_revenue(5000,450)
february_net = calculate_net_revenue(8200,1200)
print(f"${january_net} and ${february_net} and ${january_net + february_net}")
