class Car:
    def __init__(self, car_id, name, price, status):
        self.car_id = car_id
        self.name = name
        self.price = price
        self.status = status

    def introduce(self):
        print("Car ID:", self.car_id)
        print("Car name:", self.name)
        print("Price:", self.price, "euros")
        print("Status:", self.status)

    def mark_as_sold(self):
        self.status = "sold"
