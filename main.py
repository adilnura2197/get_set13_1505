class Bus:
    company = "Toshshahartrans"

    def __init__(self, number, seats):
        self.number = number
        self.seats = seats

    def show_info(self):
        print(f"Avtobus: {self.number}")
        print(f"O'rindiq: {self.seats}")


b1 = Bus(18, 40)
b2 = Bus(45, 50)

b1.show_info()
print("----------")
b2.show_info()
