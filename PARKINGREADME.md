
 Parking Fee System (Python)

A simple **Parking Fee System** built with Python. This project calculates parking charges based on the type of vehicle and the number of parking hours. It also keeps track of the total number of vehicles parked and the total revenue collected during the program's execution.

##  Features

* Calculate parking fees for:

  *  Bike
  *  Car
  *  Bus
* Accepts parking duration in hours.
* Displays the parking fee for each vehicle.
* Tracks the total number of vehicles parked.
* Calculates the total revenue earned.
* Displays a daily summary before closing the program.
* Handles invalid vehicle types and invalid menu choices.

## Technologies Used

* Python 3

##  Project Structure

```text
Parking-Fee-System/
│── parking_fee_system.py
│── README.md
```

##  How to Run

1. Make sure Python 3 is installed on your computer.
2. Download or clone this repository.
3. Open a terminal or command prompt.
4. Navigate to the project folder.
5. Run the program using:

```bash
python parking_fee_system.py
```

##  Example

```text
--- Parking Fee System ---
1. Park Vehicle
2. Exit

Enter your choice: 1
Enter vehicle type (bike/car/bus): car
Enter parking hours: 3

Parking Fee = 150

--- Parking Fee System ---
1. Park Vehicle
2. Exit

Enter your choice: 2

--- Daily Summary ---
Total Vehicles Parked: 1
Total Revenue: 150

Program Closed
```

##  Parking Rates

| Vehicle | Fee Per Hour |
| ------- | -----------: |
| Bike    |           20 |
| Car     |           50 |
| Bus     |          100 |

## 📖 Concepts Practiced

* Variables
* Functions
* Parameters and Return Values
* Conditional Statements (`if`, `elif`, `else`)
* Loops (`while`)
* User Input
* Basic Error Handling
* Program Flow Control

## Future Improvements

* Add vehicle number/registration.
* Save parking records to a file or database.
* Record entry and exit times automatically.
* Calculate fees using real timestamps instead of manually entering hours.
* Add a graphical user interface (GUI) using Tkinter or PyQt.
* Store daily reports for future reference.

##  Author

Created as a beginner Python project to practice programming fundamentals, functions, loops, and conditional statements.
