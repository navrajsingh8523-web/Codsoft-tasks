"""
Task 4: Rock-Paper-Scissors Game
Play against the computer over multiple rounds with score tracking.
"""

import random

CHOICES = ("rock", "paper", "scissors")

# Each key beats the value next to it.
BEATS = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}


def get_user_choice():
    """Ask the user for rock, paper, or scissors until a valid choice is entered."""
    while True:
        choice = input("\nChoose rock, paper, or scissors: ").strip().lower()
        if choice in CHOICES:
            return choice
        print("Invalid choice. Please type rock, paper, or scissors.")


def decide_winner(user_choice, computer_choice):
    """Return 'user', 'computer', or 'tie'."""
    if user_choice == computer_choice:
        return "tie"
    if BEATS[user_choice] == computer_choice:
        return "user"
    return "computer"


def main():
    print("============ ROCK - PAPER - SCISSORS ============")
    print("Rock beats scissors, scissors beat paper, paper beats rock.")

    user_score = 0
    computer_score = 0
    rounds = 0

    while True:
        rounds += 1
        user_choice = get_user_choice()
        computer_choice = random.choice(CHOICES)

        print(f"\nYou chose:      {user_choice}")
        print(f"Computer chose: {computer_choice}")

        winner = decide_winner(user_choice, computer_choice)
        if winner == "user":
            user_score += 1
            print("Result: You win this round!")
        elif winner == "computer":
            computer_score += 1
            print("Result: The computer wins this round.")
        else:
            print("Result: It's a tie!")

        print(f"Score -> You: {user_score} | Computer: {computer_score} (after {rounds} round(s))")

        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\n============ FINAL SCORE ============")
    print(f"You: {user_score}  |  Computer: {computer_score}")
    if user_score > computer_score:
        print("Congratulations, you won the match!")
    elif computer_score > user_score:
        print("The computer won the match. Better luck next time!")
    else:
        print("The match ended in a tie.")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
