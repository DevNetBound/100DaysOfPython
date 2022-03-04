
##################### Code Below This Line #####################

import random
import os

playing_cards = ('A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K')

# This is the size of the deck
deck_size = 2

# This is the dealer's hand (must be cleared after each play)
dealer_hand = []

# This is the player's hand (must be cleared after each play)
player_hand = []

# These are the cards used to calculate the running count
discarded_cards = []

# This is the running count
running_count = 0

# This is the true count that will decide what the play options will be based on
true_count = running_count / deck_size

# The clear() function clears the screen, so it won't be cluttered.
def clear():
    os.system("cls || clear")



def deal_card(name):
    print(f"You are adding a card to the {name}'s hand")
    while deal_card:
        card = input(f"What is the {name}'s card? ").upper()
        # This 'if' statement checks if the card is a valid card and 'returns' the card value (in uppercase if its a letter)
        if card in playing_cards:
            return card
        else:
            print("You did not provide a valid input. Please try again.\n")
            deal_card(name)



def HiLo(card_name):
    print("You are checking the value of a card.")
    if card_name == '2' or card_name == '3' or card_name == '4' or card_name == '5' or card_name == '6':
        count = 1
        return count
    elif card_name == '7' or card_name == '8' or card_name == '9':
        count = 0
        return count
    elif card_name == 'A' or card_name == '10' or card_name == 'J' or card_name == 'Q' or card_name == 'K':
        count = -1
        return count
    else:
        pass



def game_status():
    print("You are choosing to end or continue program.")
    answer = input("Are you still playing?").lower()
    if answer == 'no':
        return False
    else:
        return True 

clear()

adding_cards = True
while adding_cards:
    print(discarded_cards)
    discarded_cards.append(deal_card('discarded_cards'))
    print(discarded_cards)
    answer = input("Are you still adding cards? ")
    if answer == 'n':
        adding_cards = False
        clear()

print(discarded_cards)

for card in discarded_cards:
    value = HiLo(card)
    running_count += value

print(f"The running count is: {running_count}")
print(f"The true count is: {true_count}")
