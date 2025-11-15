print("Enter your choice: ")
print("1. Bike")
print("2. Car")
ride=input("Select your ride: ")
if ride==1 :
    print("Enter your bike choice: ")
    print("1. Scooter")
    print("2. Scooty")
    bike=int(input("Chooose your bike: "))
    if bike==1 :
        print("You have chosen a Scooter.")
    else: 
        print("You have chosen a Scooty. ")
else :
    print("Enter you car choice: ")
    print("1. SUV")
    print("2. Sedan")
    car=int(input("Choose your car: "))
    if car==1 :
        print("You have chosen an SUV. ")
    else: 
        print("You have chosen a Sedan.")