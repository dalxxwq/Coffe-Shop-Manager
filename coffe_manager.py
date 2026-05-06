from cafe_menu import menu
order_list = []
total_price = 0

name = input("Welcome to our cozy coffee shop! ☕ What is your name? ")
print(f"Oh {name} nice to meet u! So there is menu. ")
print("\n--- OUR MENU ---")
for item, price in menu.items():
    print(f"{item} - {price} UAH")
print("----------------\n")

while True:
    user_choice = input("Enter coffe name (or type 'stop' to finish): ").strip()

    if user_choice.lower() == "stop":
        print(f"Order processing finished! Thanks {name} for ordering! Ur final amount due is {total_price} UAH")
        break

    try:
        formatted_choice = user_choice.strip().title()

        price = menu[formatted_choice]

        order_list.append(formatted_choice)
        print(f"Added {formatted_choice} to ur order. (+{price} UAH)")
        total_price += price
    except KeyError:
        print("❌ Sorry, we don't have this item in our menu. Please try again!")
