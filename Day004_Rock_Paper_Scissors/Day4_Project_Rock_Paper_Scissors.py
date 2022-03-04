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

#Write your code below this line 👇
import random

rps = [rock, paper, scissors]
word = ["rock", "paper", "scissors"]
# print(rps)
# print(len(rps))
random_rps = random.randint(0, len(rps) - 1)
# print(random_rps)

options = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n")
  
# print(type(options))

# print(options=="0")

if options == "0" or options == "1" or options == "2" or options == "3":
    choice = int(options)

    if choice >= 3 or choice < 0:
        print("Seems like a Mystery is afoot!")
    else:
        if choice == 0:
            print(rps[choice])
            print(word[choice])
        elif choice == 1:
            print(rps[choice])
            print(word[choice])
        elif choice == 2:
            print(rps[choice])
            print(word[choice])
        if choice < 3 and choice >= 0:
            print(f"You chose {word[choice]}.")
        
        bot_choice = random.randint(0, 2)
        if bot_choice == 0:
            print(rps[bot_choice])
            print(word[bot_choice])
        if bot_choice == 1:
            print(rps[bot_choice])
            print(word[bot_choice])
        if bot_choice == 2:
            print(rps[bot_choice])
            print(word[bot_choice])
        if bot_choice >= 3 or bot_choice < 0:
            print("The Computer agrees, a Mystery is afoot!")
        if bot_choice < 3 and bot_choice >= 0:
            print(f"The Computer chose {word[bot_choice]}.")

        if choice == bot_choice and choice < 3 and choice >= 0:
            print("Its a draw.")
        elif choice == 0 and bot_choice == 1:
            print("You lose!")
        elif choice == 1 and bot_choice == 2:
            print("You lose!")
        elif choice == 2 and bot_choice == 0:
            print("You lose!")
        elif choice < 3 and choice >= 0:
            print("You win!")
        else:
            print("It's a big mystery!")
else:
    print("You typed an invalid number. You lose.")

# I did it pretty well.

# correct solution below
# import random

# game_images = [rock, paper, scissors]

# user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
# if user_choice >= 3 or user_choice < 0:
#     print("You typed an invalid number, you lose.")
# else:
#     print(game_images[user_choice])
#     computer_choice = random.randint(0, 2)

#     print(f"Computer chose: ")
#     print(game_images[computer_choice])

#     if user_choice == 0 and computer_choice == 2:
#         print("You win!")
#     elif computer_choice > user_choice:
#         print("You lose!")
#     elif computer_choice < user_choice:
#         print("You win!")
#     elif computer_choice == user_choice:
#         print("It's a draw.")
#     elif computer_choice == user_choice:
#         print("You lose.")
