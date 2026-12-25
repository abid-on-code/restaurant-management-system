# Restaurant Management System

A menu-driven, command-line restaurant management application built with Python. It lets users manage food items, take orders, calculate bills, and view a sales summary.

## Features

- Display the food menu with item IDs and prices.
- Add new food items and prevent duplicate IDs.
- Take orders with positive quantities.
- View items in the current order.
- Calculate the total bill.
- Display a sales summary.
- Navigate the system through a numbered menu.

## Technology

- Python 3
- No external packages required

## Python Concepts Applied

- Lists and dictionaries
- Functions
- `for` and `while` loops
- Conditional statements
- User input
- Basic arithmetic and data validation

## Project Structure

```text
restaurant-management-system/
├── restaurant.py
└── README.md
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python restaurant.py
   ```

## Example Output

```text
RESTAURANT MANAGEMENT SYSTEM
1. Show food menu
2. Add food item
3. Take order
4. View current order
5. Calculate bill
6. Sales summary
7. Exit
Enter choice: 3

FOOD MENU
1 Rice 50
2 Chicken 150
3 Vegetables 60
4 Water 20
Enter food ID: 2
Enter quantity: 2
Order added.
```

Selecting option 5 then displays:

```text
Total bill: 300
```

## Current Limitations

- Menu items and orders are stored in memory and reset when the program exits.
- The sales summary counts order entries, not the sum of item quantities.

## Author

MD. ABID KHAN
