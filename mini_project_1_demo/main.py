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
#     - If "Tea": Ask "Green or Black?"
#     - If "Smoothie": Ask "Strawberry or Mango?"
# 4.  Finally, ask them what size they want (e.g., "Small", "Medium", "Large").
# 5.  Calculate the price based on the drink and size.
# 6.  Print a complete order summary for the customer, including the total price.
#


def drink_order_program():
    """
    Main function to run the drink order program.
    This demonstrates the 'def' (function) concept from Unit 1, Week 2.
    """

    # --- 1. Welcome & Introduction ---
    # We start with a friendly welcome.
    print("=" * 30)
    print(" Welcome to MCY Coffee & More! ")
    print("=" * 30)
    print("\nLet's get your order started.\n")

    # --- 2. Get Main Drink Choice ---
    # We use input() to get user text.
    # We use .strip() to remove extra spaces.
    # We use .capitalize() to make the first letter uppercase (e.g., "coffee" -> "Coffee")
    # This makes our `if` statements much more reliable.

    print("What can we get for you today?")
    print("  1. Coffee")
    print("  2. Tea")
    print("  3. Smoothie")

    # We store the user's choice in a variable.
    drink_choice = input("Enter your choice (1, 2, or 3): ").strip()

    # We also initialize variables we'll need later.
    # Setting a base price helps avoid errors.
    base_price = 0
    drink_type = ""
    drink_detail = ""

    # --- 3. Nested Conditionals (if/elif/else) ---
    # This is the core logic of Unit 1.
    # We use an `if` block to check the main choice.

    if drink_choice == "1" or drink_choice.lower() == "coffee":
        drink_type = "Coffee"
        base_price = 3.00

        # This is a "nested" input and conditional.
        # We ask a follow-up question *inside* the first `if` block.
        print("\n--- Coffee Options ---")
        detail_choice = input("Would you like that 'Hot' or 'Iced'? ").strip().capitalize()

        if detail_choice == "Hot":
            drink_detail = "Hot Coffee"
        elif detail_choice == "Iced":
            drink_detail = "Iced Coffee"
            base_price += 0.50  # Iced costs 50 cents more
        else:
            print("Sorry, that's not a valid option. We'll make it Hot.")
            drink_detail = "Hot Coffee"

    elif drink_choice == "2" or drink_choice.lower() == "tea":
        drink_type = "Tea"
        base_price = 2.50

        print("\n--- Tea Options ---")
        detail_choice = input("Would you like 'Green' or 'Black' tea? ").strip().capitalize()

        if detail_choice == "Green":
            drink_detail = "Green Tea"
        elif detail_choice == "Black":
            drink_detail = "Black Tea"
        else:
            print("Sorry, that's not a valid option. We'll make it Black.")
            drink_detail = "Black Tea"

    elif drink_choice == "3" or drink_choice.lower() == "smoothie":
        drink_type = "Smoothie"
        base_price = 4.50

        print("\n--- Smoothie Options ---")
        detail_choice = input("Would you like 'Strawberry' or 'Mango'? ").strip().capitalize()

        if detail_choice == "Strawberry":
            drink_detail = "Strawberry Smoothie"
        elif detail_choice == "Mango":
            drink_detail = "Mango Smoothie"
        else:
            print("Sorry, that's not a valid option. We'll make it Strawberry.")
            drink_detail = "Strawberry Smoothie"

    else:
        # This `else` catches any invalid main choice.
        print("\nSorry, that's not a valid menu item.")
        print("Please restart your order.")
        # We use 'return' to exit the function early if the order is invalid.
        return

    # --- 4. Get Size Choice & Calculate Price ---
    # This section demonstrates using `if/elif/else` for calculations.

    print("\n--- Select a Size ---")
    print("  1. Small")
    print("  2. Medium (+ $1.00)")
    print("  3. Large (+ $2.00)")

    size_choice = input("Enter size (1, 2, or 3): ").strip()

    size_name = ""
    size_modifier = 0.00

    if size_choice == "1" or size_choice.lower() == "small":
        size_name = "Small"
        size_modifier = 0.00
    elif size_choice == "2" or size_choice.lower() == "medium":
        size_name = "Medium"
        size_modifier = 1.00
    elif size_choice == "3" or size_choice.lower() == "large":
        size_name = "Large"
        size_modifier = 2.00
    else:
        print("Sorry, that's not a valid size. We'll make it a Small.")
        size_name = "Small"
        size_modifier = 0.00

    # --- 5. Calculate Final Price ---
    # This demonstrates arithmetic operators.
    # The 'total_price' is a new variable based on others.
    total_price = base_price + size_modifier

    # --- 6. Print Order Summary ---
    # This demonstrates printing variables and using "f-strings" for formatting.
    # f-strings (f"...") are a modern way to put variables into strings.
    # The :.2f formats the price to 2 decimal places (e.g., 5.5 -> 5.50)

    print("\n" + "=" * 30)
    print("--- YOUR ORDER SUMMARY ---")
    print(f"  Item:   {drink_detail}")
    print(f"  Size:   {size_name}")
    print("----------------------------")
    print(f"  TOTAL:  ${total_price:.2f}")
    print("=" * 30)
    print("\nThank you for your order! Please pay at the counter.")


# --- This is the standard Python way to run the main function ---
# We check if this file is being run directly (not imported).
if __name__ == "__main__":
    drink_order_program()
