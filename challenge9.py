class Client:
    def __init__(self, company, mrr, status):
        self.company = company
        self.mrr = mrr
        self.status = status
    def get_arr(self):
        return self.mrr * 12
    def upgrade(self, extra_mrr):
        self.mrr += extra_mrr
    def cancel(self):
        self.status = "churned"
        self.mrr = 0
c1 = Client("Apex Logistics", 800, "active")
c2 = Client("Zenith Labs", 1200, "active")
print(f"{c1.company} and ${c1.get_arr()}")
c1.upgrade(400)
print(f"${c1.mrr} and ${c1.get_arr()}")
c2.cancel()
print(f"{c2.company}, {c2.status} and ${c2.mrr}")
