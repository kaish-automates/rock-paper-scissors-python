rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''


player_choice = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n")
import random
computer_choice = random.choice([rock,paper,scissors])
if player_choice =="0":
    print(rock)
    if computer_choice == rock:
        print("Computer choose:")
        print(rock)
        print("It's a tie...")
    if computer_choice == paper:
        print("Computer choose:")
        print(paper)
        print("You lost...")
    if computer_choice == scissors:
        print("Computer choose:")
        print(scissors)
        print("You won...")

if player_choice == "1":
    print(paper)
    if computer_choice == rock:
        print("Computer choose:")
        print(rock)
        print("You won...")
    if computer_choice == paper:
        print("Computer choose:")
        print(paper)
        print("It's a tie...")
    if computer_choice == scissors:
        print("Computer choose:")
        print(scissors)
        print("You lost...")

if player_choice == "2":
    print(scissors)
    if computer_choice == rock:
        print("Computer choose:")
        print(rock)
        print("You lost...")
    if computer_choice == paper:
        print("Computer choose:")
        print(paper)
        print("You won...")
    if computer_choice == scissors:
        print("Computer choose:")
        print(scissors)
        print("It's a tie...")