vehicles = 0
revenue = 0


def calculate_fee(vehicle, hours):
    if vehicle == "bike":
        return 20 * hours
    elif vehicle == "car":
        return 50 * hours
    elif vehicle == "bus":
        return 100 * hours
    else:
        return -1  


while True:

    print("--- Parking Fee System ---")
    print("1. Park Vehicle")
    print("2. Exit")

    system = input("Enter your choice: ")

    if system == "1":

        vehicle = input("Enter vehicle type (bike/car/bus): ")
        hours = int(input("Enter parking hours: "))

        fee = calculate_fee(vehicle, hours)

        if fee == -1:
            print("Invalid vehicle type!")

        else:
            print("Parking Fee =", fee, )

            vehicles += 1
            revenue += fee

    elif system == "2":

        print("--- Daily Summary ---")
        print("Total Vehicles Parked:", vehicles)
        print("Total Revenue:", revenue, )

        print("Program Closed")
        break

    else:
        print("Invalid choice! Try again.")