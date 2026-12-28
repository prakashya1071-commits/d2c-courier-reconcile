clients = [
    {"name": "Apex Logistics", "mrr": 800, "active": True},
    {"name": "Nova Retail", "mrr": 250, "active": False},
    {"name": "Zenith Labs", "mrr": 1200, "active": True}
]
active_mrr = 0
lost_mrr = 0
for client in clients:
    if client["active"]:
        active_mrr += client["mrr"]
        print(f"ACTIVE: {client['name']}(${client['mrr']}/mo)")
    else:
        lost_mrr += client["mrr"]  
        print(f"CHURNED: {client['name']} (Lost${client['mrr']}/mo)")

print(f"${active_mrr} and ${lost_mrr}")