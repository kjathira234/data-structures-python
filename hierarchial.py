class CentralGovernment:
    def rules(self):
        print("Central Government makes national policies")

class Kerala(CentralGovernment):
    def festival(self):
        print("Kerala celebrates Onam")


class TamilNadu(CentralGovernment):
    def temple(self):
        print("Tamil Nadu is famous for Meenakshi Temple")

k = Kerala()
t = TamilNadu()

k.rules()
k.festival()

t.rules()
t.temple()