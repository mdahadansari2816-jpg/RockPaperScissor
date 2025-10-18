import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_winner(user, computer):
    if user == computer:
        return "It's a tie."
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "You win!"
    else:
        return "You lose."

print("Welcome to the Rock-Paper-Scissors Game!")

user_score = 0
computer_score = 0

while True:
    user_choice = input("Enter rock, paper, or scissors: ").lower()

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please try again.")
        continue

    computer_choice = get_computer_choice()
    print(f"\nYou chose: {user_choice.capitalize()} | Computer chose: {computer_choice.capitalize()}")

    result = get_winner(user_choice, computer_choice)
    print("Result:", result)

    if "win" in result.lower():
        user_score += 1
    elif "lose" in result.lower():
        computer_score += 1

    print(f"Current Score -> You: {user_score} | Computer: {computer_score}")
    print("-" * 40)

    play_again = input("Do you want to play again? (y/n): ").lower()
    if play_again != "y":
        print("\nThanks for playing!")
        print(f"Final Score -> You: {user_score} | Computer: {computer_score}")
        break