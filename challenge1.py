name = input("Company name: ")
Active_clients = int(input("Active clients: "))
Canceled_clients = int(input("Canceled Clients: "))
churn = ((Canceled_clients/Active_clients) * 100)

print(f"{name} has a churn rate of {churn}%")
