# MCY Python Foundation Course
# Mini-Project 1
# Project: The Drink Order Program
#
# --- STUDENT PROMPT ---
#
# **Objective:** Build an interactive program that takes a customer's drink order.
#
# **Your Task:**
# 1.  Welcome the customer.
# 2.  Ask them to choose a drink (e.g., "Coffee", "Tea", "Smoothie").
# 3.  Based on their choice, ask a follow-up question.
#     - If "Coffee": Ask "Hot or Iced?"
#     - If "Tea": Ask "Green or Myanmar Tea?"
#     - If "Smoothie": Ask "Strawberry or Mango?"
# 4.  Finally, ask them what size they want (e.g., "Small", "Medium", "Large").
# 5.  Calculate the price based on the drink and size.
# 6.  Print a complete order summary for the customer, including the total price.
# KISS - Keep It Simple Stupid


def show_welcome_message():
    print("Welcome to the Mini Project Refractor")
    print("Welcome to the MCY Coffee Shop")
    print("=" * 30)
    print("Hello Customer")
    print("=" * 30)
    print("""
    Available Menu
    
    1) Coffee
    2) Tea
    3) Smoothie
    
    """)


def main():
    # 3$ for each drink
    base_price = 3.0  # 3.0$
    cup_price = 1.0  # 1.0$

    drink_type = input("Please select a drink type (1, 2 or 3): ").strip()
    drink_type = int(drink_type)  # change to number (integer) 1, or 2 or 3

    if drink_type == 1:
        print("""
        1. Hot 
        2. Iced
        """)
        coffee_type = input("Please select a coffee type (Hot or Iced): ").strip()  # result: Hot or Iced
        if coffee_type == "Hot":
            base_price = base_price + 0.5  # 3.5$
        elif coffee_type == "Iced":
            base_price = base_price
        else:
            print("We just selected for Hot coffee for you.")
            base_price = base_price + 0.5  # 3.5$


    elif drink_type == 2:
        print("""
           1. Green
           2. Myanmar Tea
           """)
        tea_type = input("Please select a tea type (Green or Myanmar): ").strip()
        if tea_type == "Green":
            base_price = base_price + 0.5
        elif tea_type == "Myanmar":
            base_price = base_price + 2
        else:
            print("We just selected for Green tea for you.")
            base_price = base_price + 0.5

    elif drink_type == 3:
        print("""
          1. Strawberry
          2. Mango
          """)
        smoothie_type = input("Please select a smoothie type (Strawberry or Mango): ").strip()
        if smoothie_type == "Strawberry":
            base_price = base_price + 0.5
        elif smoothie_type == "Mango":
            base_price = base_price
        else:
            print("We just selected for Strawberry for you.")
            base_price = base_price + 0.5

    else:
        print("We don't have any other options")
        print("Please restart the program")

    cup_size = input("Please select cup size: (Small, Medium, Large): ").strip()
    if cup_size == "Small":
        cup_price = cup_price
    elif cup_size == "Medium":
        cup_price = cup_price + 0.5  # add 0.5$ for medium cup size
    elif cup_size == "Large":
        cup_price = cup_price + 1  # add 1$ for large cup size

    else:
        print("We don't have any other cup size.")
        print("We selected small size for you")
        cup_price = cup_price

    # order summary
    total_price = base_price + cup_price

    print("=" * 30)
    print("Your Order Summary")
    print("=" * 30)
    print(f"Total Price for your order {total_price}$")


try:
    show_welcome_message()
    main()
except Exception:
    print("We don't have any other options")
    print("Please restart the program")
    exit(1)


