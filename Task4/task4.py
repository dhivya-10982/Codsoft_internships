import random

user_score = 0
computer_score = 0

print("Welcome to Rock–Paper–Scissors Game")
print("Instructions:")
print("1. Type rock, paper, or scissors to play")
print("2. Type exit to quit the game")
print("-" * 40)

while True:
    # User input
    user_choice = input("\nEnter your choice (rock/paper/scissors): ").lower()

    if user_choice == "exit":
        print("\nThank you for playing.")
        break

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please enter rock, paper, or scissors.")
        continue

    # Computer selection
    computer_choice = random.choice(["rock", "paper", "scissors"])

    print("\nYour choice:", user_choice)
    print("Computer's choice:", computer_choice)

    # Game logic
    if user_choice == computer_choice:
        print("Result: It's a tie.")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("Result: You win this round.")
        user_score += 1
    else:
        print("Result: You lose this round.")
        computer_score += 1


    print("User:", user_score)
    print("Computer:", computer_score)


    play_again = input("\nDo you want to play another round? (yes/no): ").lower()
    if play_again != "yes":
        print("\nFinal Score")
        print("User:", user_score)
        print("Computer:", computer_score)
        print("Game Over.")
        break
