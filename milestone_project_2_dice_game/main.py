# Player, Computer
# Point 50, Computer 50
# Bet => 10 points
# Dice (2) Dices -> Result = Winner
# If the player win -> deduct 10 points
# player 60, computer 40
import random


def dice_game():
    player_points = 50
    computer_points = 50
    round = 1

    print("*" * 30)
    print("Welcome to MCY Dice Game")
    print("*" * 30)

    while True:
        print(f"Round: {round} | Player: {player_points} | Computer: {computer_points}")
        print("=" * 30)

        bet = int(input("Please enter your bet point: "))

        player_result = roll_dice()
        computer_result = roll_dice()

        print(f"\n Player result: {player_result} | Computer result: {computer_result}")
        print("=" * 30)

        print("Current Round", round)
        if player_result > computer_result:
            print("You win this round!")
            player_points = player_points + bet
            computer_points = computer_points - bet
        elif player_result < computer_result:
            print("You lose this round!")
            computer_points = computer_points + bet
            player_points = player_points - bet
        else:
            print("Tile!")

        if player_points <= 0 or computer_points <= 0:
            print("Game Over!")
            if player_points > 0:
                print("👑 You win this round!")
                break
            else:
                print("😭 You lose this round!")
                break
        round = round + 1


def roll_dice():
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    return dice1 + dice2


try:
    dice_game()
except ValueError:
    print("Please restart the game!")
    exit(1)
except Exception:
    print("Please restart the game!")
    exit(1)
