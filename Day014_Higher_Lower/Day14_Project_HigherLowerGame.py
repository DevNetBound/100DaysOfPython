import random
import os

def clear():
    os.system("cls || clear")

############### DO NOT CHANGE CODE ABOVE ###############

import random

# STEP 1 - IMPORT ART, GAME_DATA

from game_data import data
from art import logo, vs

# STEP 2 - AREA OF THE GAME TABLE

in_play_items = []

discarded_items = []

slotOne = []

slotTwo = []

# STEP - 3 - add items to in play pile and shuffle it

in_play_items.extend(data)

random.shuffle(in_play_items)

# STEP 4 - Shuffle inPlayItems again then Randomly PICK and REMOVE an item from the inPlayItems, 
# copy it to discard pile AND return the 'item' as the result of the function 'deal_item()'
# 'def' stands for the word 'define'

def deal_item():
    random.shuffle(in_play_items)
    item = in_play_items.pop(len(in_play_items) - 1)
    discarded_items.append(item)
    return item

clear()

# STEP 5 - add the items

slotOne.append(deal_item())
slotTwo.append(deal_item())

# STEP 6 - compare the items

def SlotOneIsHigher():
    if slotOne[0]['follower_count'] >= slotTwo[0]['follower_count']:
        return True
    elif slotOne[0]['follower_count'] <= slotTwo[0]['follower_count']:
        return False

def SlotTwoIsHigher():
    if slotTwo[0]['follower_count'] >= slotOne[0]['follower_count']:
        return True
    elif slotTwo[0]['follower_count'] <= slotOne[0]['follower_count']:
        return False

game_on = True
wins = 0
while game_on:
    clear()

    print(f"{logo}")
    if wins > 0:
        print(f"You are Correct! Your current score is {wins}.")
    print(f"Compare A: {slotOne[0]['name']}, a {slotOne[0]['description']}, from {slotOne[0]['country']}.")
    print(f"{vs}")
    print(f"Compare B: {slotTwo[0]['name']}, a {slotTwo[0]['description']}, from {slotTwo[0]['country']}.")

    print(f"A has {slotOne[0]['follower_count']}")
    print(f"B has {slotTwo[0]['follower_count']}")
    print(f"We have {len(in_play_items)} items left.")

    choice = input("What is your choice?: ").upper()

    selection_time = True

    while selection_time:
        if choice == 'A':
            SlotOneIsHigher()
            selection_time = False
            break
        elif choice == 'B':
            SlotTwoIsHigher()
            selection_time = False
            break
        else:
            print("Try again.")
            choice = input("What is your choice?: ").upper()
    
    # print(f"Slot 1 has {slotOne}")
    # print(SlotOneIsHigher())
    # print(f"Slot 2 has {slotTwo}")
    # print(SlotTwoIsHigher())

    if selection_time == False:
        if SlotOneIsHigher() == True and choice == 'A':
            # print(f"{slotOne[0]['name']} has more followers")
            # print("Good job~")
            wins += 1
        elif SlotTwoIsHigher() == True and choice == 'B':
            # print(f"{slotTwo[0]['name']} has more followers")
            # print("Good job!")
            wins += 1
        else:
            print("Good game.")
            print(f"{slotOne[0]['name']} has {slotOne[0]['follower_count']} followers")
            print(f"{slotTwo[0]['name']} has {slotTwo[0]['follower_count']} followers")
            print(f"You got {wins} correct.")
            break
    
    if in_play_items == []:
        game_on = False
        print(in_play_items)
        break

    slotOne = []
    slotOne.extend(slotTwo)
    slotTwo = []
    slotTwo.append(deal_item())

    # input("Press Enter to continue.")


























# print(slotOne[0]['follower_count'])
# print(slotTwo[0]['follower_count'])
# print(discarded_items)

# print(len(in_play_items))

