import random

user_points = 0
computer_points = 0

while True:
    user_input = input("Chose r (rock), p (paper), s (scissors) or q (quit): ").lower()
    if user_input == "q":
        print("Thanks for playing!")
        break

    if user_input not in ["r", "p", "s"]:
        print("Invalid input. Please try again.")
        continue

    computer_input = random.choice(["r", "p", "s"])
    print(f"Computer chose: {computer_input}")

    if user_input == computer_input:
        print("It's a tie!")
    elif (user_input == "r" and computer_input == "s") or \
         (user_input == "p" and computer_input == "r") or \
         (user_input == "s" and computer_input == "p"):
        print("You win!")
        user_points += 1
    else:
        print("Computer wins!")
        computer_points += 1

print(f"Final score - You: {user_points}, Computer: {computer_points}")