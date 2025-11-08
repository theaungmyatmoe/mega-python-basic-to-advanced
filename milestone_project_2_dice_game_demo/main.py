# MCY Python Foundation Course
# Unit 2, Week 4: Mini-Project 2
# Project: "Roll for the Win" Dice Game
#
# --- STUDENT PROMPT ---
#
# **Objective:** Build an interactive two-player (Player vs. Computer) dice game.
#
# **Your Task:**
# 1.  **Import:** You will need to use the `random` module. Start your file with:
#     `import random`
# 2.  **Set Up Game:**
#     - Both the `player_points` and `computer_points` start at 50.
# 3.  **Create Game Loop:** Create a `while` loop that continues as long as both players have more than 0 points.
# 4.  **Get Player's Bet:**
#     - Ask the player how many points they want to bet (e.g., 5, 10).
#     - **Validation:** Make sure the bet is a valid number and not more points than the player has.
# 5.  **Roll the Dice:**
#     - Create a function `roll_two_dice()` that "rolls" two 6-sided dice.
#     - It should `return` the total of the two dice (a number between 2 and 12).
#     - You will use `random.randint(1, 6)` for this.
# 6.  **Compare Rolls:**
#     - Call your `roll_two_dice()` function once for the player and once for the computer.
#     - Print what each player rolled.
# 7.  **Determine Winner:**
#     - If the player's roll is higher: They win the bet (add points to player, subtract from computer).
#     - If the computer's roll is higher: They lose the bet (subtract points from player, add to computer).
#     - If it's a tie: Print "It's a tie! The bet is returned."
# 8.  **Show Scores:** After each round, print the new scores for the player and computer.
# 9.  **Game Over:**
#     - The loop will end when one player hits 0 points.
#     - Print a "Game Over" message and declare the final winner.
#
# --- COACH'S SOLUTION & COMMENTS ---

# --- 1. Import ---
# This is a new concept for Unit 2. We are importing a "module"
# which is a library of code someone else wrote.
# `random` gives us access to functions for generating random numbers.
import random


def play_dice_game():
    """
    Main function to run the "Roll for the Win" dice game.
    """

    # --- 2. Set Up Game ---
    # We initialize our main variables.
    player_points = 50
    computer_points = 50
    current_round = 1

    print("=" * 35)
    print(" Welcome to MCY 'Roll for the Win'! ")
    print("=" * 35)
    print(f"You and the computer both start with {player_points} points.")
    print("Bet your points and roll higher to win!")

    # --- 3. Create Game Loop ---
    # This `while` loop continues as long as BOTH players are "alive".
    # This demonstrates the `and` logical operator.
    while player_points > 0 and computer_points > 0:
        print("\n" + "-" * 15 + f" Round {current_round} " + "-" * 15)
        print(f"Player: {player_points} points | Computer: {computer_points} points")

        # --- 4. Get Player's Bet ---
        # This is a nested `while True` loop for input validation.
        # This is a very common and important pattern.
        bet = 0
        while True:
            try:
                # We use int() to try and convert the input string to a number.
                bet_input = input("How many points do you want to bet? ")
                bet = int(bet_input)

                # Check if the bet is valid
                if bet <= 0:
                    print("You must bet at least 1 point.")
                elif bet > player_points:
                    print(f"You can't bet more than you have! (Your points: {player_points})")
                else:
                    break  # The bet is valid, so we exit the input loop.

            except ValueError:
                # This `except` block "catches" the error if the user types
                # something that isn't a number (e.g., "five" or "abc").
                # This is a preview of Unit 3's Exception Handling.
                print("Invalid input. Please enter a number.")

        # --- 5. Roll the Dice ---
        # We call our helper function (defined below) to get the rolls.
        player_roll = roll_two_dice("Player")
        computer_roll = roll_two_dice("Computer")

        # --- 6. & 7. Compare Rolls & Determine Winner ---
        print(f"\nPlayer rolled: {player_roll}")
        print(f"Computer rolled: {computer_roll}")

        if player_roll > computer_roll:
            print(f"\nYou win the round! You won {bet} points.")
            player_points += bet
            computer_points -= bet

        elif computer_roll > player_roll:
            print(f"\nThe computer wins the round! You lost {bet} points.")
            player_points -= bet
            computer_points += bet

        else:
            # --- 7. Handle a Tie ---
            print("\nIt's a tie! No points are exchanged.")

        # Increment the round counter
        current_round += 1

    # --- 9. Game Over ---
    # The `while` loop has ended, which means one player hit 0.
    print("\n" + "=" * 35)
    print("--- GAME OVER ---")
    print(f"Final Score: Player ({player_points}) | Computer ({computer_points})")

    if player_points > 0:
        print("Congratulations! You won the game!")
    else:
        print("Oh no! The computer won. Better luck next time!")


# --- Helper Function: Roll the Dice ---
# This demonstrates writing our own function that `return`s a value.
def roll_two_dice(roller_name):
    """
    Simulates rolling two 6-sided dice and returns their sum.
    """
    # `random.randint(1, 6)` picks a random whole number between 1 and 6.
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2

    # We print this *inside* the function to show what's happening.
    print(f"  ...{roller_name} is rolling... [ {die1} + {die2} ]")

    # The `return` keyword sends the `total` value back
    # to wherever the function was called.
    return total


# --- This is the standard Python way to run the main function ---
if __name__ == "__main__":
    play_dice_game()

raise ValueError("sucker")