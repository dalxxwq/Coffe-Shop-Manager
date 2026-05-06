# Coffe Shop Manager

A simple console-based Python app for taking orders in a coffee shop. The program shows the menu, lets the customer choose drinks or desserts, adds selected items to the order, and calculates the final price.

## Features

- asks the customer for their name;
- displays the coffee shop menu with prices in UAH;
- accepts multiple order items;
- finishes the order when the user types `stop`;
- calculates the total order price;
- shows an error message if an item is not available in the menu.

## Project Structure

```text
Coffe Shop Manager/
|-- cafe_menu.py
|-- coffe_manager.py
`-- README.md
```

## Files

- `coffe_manager.py` - the main program file. It starts the app, displays the menu, handles user input, and calculates the total price.
- `cafe_menu.py` - contains the `menu` dictionary with item names and prices.

## Requirements

- Python 3.x

No external libraries are required.

## How to Run

Open the project folder:

```powershell
cd "E:\self-development\week7\Coffe Shop Manager"
```

Run the program:

```powershell
python coffe_manager.py
```

If `python` does not work, try:

```powershell
py coffe_manager.py
```

## Example

```text
Welcome to our cozy coffee shop! What is your name? Anna
Oh Anna nice to meet u! So there is menu.

--- OUR MENU ---
Espresso - 40.0 UAH
Cappuccino - 60.0 UAH
Latte - 65.0 UAH
...

Enter coffe name (or type 'stop' to finish): latte
Added Latte to ur order. (+65.0 UAH)

Enter coffe name (or type 'stop' to finish): cheesecake
Added Cheesecake to ur order. (+80.0 UAH)

Enter coffe name (or type 'stop' to finish): stop
Order processing finished! Thanks Anna for ordering! Ur final amount due is 145.0 UAH
```

## How to Edit the Menu

Open `cafe_menu.py` and add a new item to the `menu` dictionary:

```python
menu = {
    "Espresso": 40.0,
    "Latte": 65.0,
    "New Drink": 90.0,
}
```

After saving the file, the new item will appear in the menu the next time you run the program.

## Notes

Menu item names are formatted with `.title()`, so inputs like `latte`, `LATTE`, and `Latte` are treated as `Latte`.
