from car import Car
print("Current cars for sale:\n")
car_list = []
car_list.append(Car(101, "Volkswagen Golf", 25000, "available"))
Car(101, "Volkswagen Golf", 25000, "available").introduce()
print()
car_list.append(Car(102, "BMW M3", 60000, "available"))
Car(102, "BMW M3", 60000, "available").introduce()
user = int(input("\nEnter the ID of the car you want to mark as sold:\n"))
print("\nUpdated car list:\n")
for car in car_list:
    if car.car_id == user:
        car.mark_as_sold()
for car in car_list:
    car.introduce()
    print()
