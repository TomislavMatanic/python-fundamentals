import random

print("Welcome to the rock, paper scissor game")
print("The rules are: ")
print("Rock defeats Scissors")
print("Scissors defeats Paper ")
print("Paper defeats Rock")
print("If both players choose the same option, the round ends in a draw.")

name = input("Please enter your name: ")
print("Good luck", name)

choices = [1, 2, 3]

while True:
    print("1 - rock")
    print("2 - paper")
    print("3 - scissors")
    print("4 - Quit")

    choice = random.choice(choices)
    users_choice = int(input("Please enter your choice: "))

    if users_choice == 4:
        print("Game over")
        break
    elif users_choice not in choices:
        print("Invalid input")
        continue

    print("Computer chose:", choice)

    if users_choice == choice:
        print("It's a draw!")
    elif users_choice == 1 and choice == 3:
        print("You win")
    elif users_choice == 2 and choice == 1:
        print("You win")
    elif users_choice == 3 and choice == 2:
        print("You win")
    else:
        print("You lose")
