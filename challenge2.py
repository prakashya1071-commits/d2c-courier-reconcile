mrr = int(input("Monthly Recurring Revenue: "))
churn = float(input( "Monthly Churn Rate: "))
if churn > 5.0:
    print("CRITICAL: High churn risk! Schedule founder call imediately.")
elif mrr >= 500:
    print("VIP ACCOUNT: healthy high value client.")
else:
    print("STANDARD ACCOUNT: Normal healthy client")
    