
##################### Code Below This Line #####################

import random
import os

playing_cards = ('A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K')

# DICTIONARY is for use in the future when I change up the program to use the dictionary, might be better, might not be better.
# update: I'm thinking about using a dictionary for the discarded cards with their values instead...
DICTIONARY = {
    'A': 1, 
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, 
    '7': 7, '8': 8, '9': 9, 
    '10': 10, 'J': 10, 'Q': 10, 'K': 10
}

# This is the size of the deck
deck_size = 2

# This is the dealer's hand (must be cleared after each play)
dealer_hand = []

# This is the player's hand (must be cleared after each play)
player_hand = []

prior_player_cards = []

# These are the cards currently in play on the table and is used to calculate running count with discarded cards
# in_play_cards are dealer_hand, player_hand, and other cards
in_play_cards = []

# These are the cards out of play used to calculate the running count with in_play cards
discarded_cards = []

# This is the running count
running_count = 0

# This is the true count that will decide what the play options will be based on
true_count = running_count / deck_size

# The clear() function clears the screen, so it won't be cluttered.
def clear():
    os.system("cls || clear")

# setting value for each card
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

# this function globally edits the running count variable above.
def RunningCount():
    # This is the running count
    global running_count
    for card in discarded_cards:
        running_count += HiLo(card)

# this function outputs the true count, and also globally modifies 'true_count' variable from the top of this program
def TrueCount():
    global true_count
    # This is the true count that will decide what the play options will be based on
    true_count = running_count / deck_size
    print(true_count)

# add card to selected hand
def deal_card(name):
    while deal_card:
        card = input(f"List card: ").upper()
        # This 'if' statement checks if the card is a valid card and 'returns' the card value (in uppercase if its a letter)
        if card in playing_cards:
            return card
        else:
            print("You did not provide a valid input. Please try again.\n")
            # this deal_card below was messing up code, since this is in a while loop, there was no need to return function with its name
            # deal_card(name)

# add card to selected hand
def prior_deal_card(card):
    while deal_card:
        # This 'if' statement checks if the card is a valid card and 'returns' the card value (in uppercase if its a letter)
        if card in playing_cards:
            return card
        # Else statement is temporary until later
        else:
            ## print("You did not provide a valid input. Please try again next time.\n")
            return 0
            ## break

def insurance_check():
    print("This is the illustrious18 check")
    # compare true count and illustrious18 index
	# if true count is higher than index, print ('take INSURANCE offer')

def index_check():
    pass
    # compare the true count with the Illustrious18 count
    # Then return the print statement 'hit' or 'stand'
    # the shuffle function resets all global variables listed at the top of this program, use only if dealer shuffles

def shuffle():
    global dealer_hand
    global player_hand
    global discarded_cards
    global running_count
    dealer_hand = []
    player_hand = []
    discarded_cards = []
    running_count = 0

def game_status():
    print("You are choosing to end or continue program.")
    answer = input("Are you still playing?").lower()
    if answer == 'no':
        return False
    else:
        return True

# use this variable as a switch at the end of the program, to restart or not
is_game_over = False

while not is_game_over:

    clear()

    print(f"The true count is {int(true_count)}.")


    prior_players = input("Cards prior to your turn? or after your turn ('y' or 'n'): ")
    if prior_players == 'y':
        on_table = input("Type which cards were played from the other players not including the dealer? Separated by a space:\n").upper()
        prior_player_cards = on_table.split()
        for item in prior_player_cards:
            in_play_cards.append(prior_deal_card(item))
        # print(in_play_cards)
        # the .remove option does not remove all the duplicates for some reason
        # for item in in_play_cards:
        #     in_play_cards.remove(0)
        # will re-visit this at a later date
        # update: the .extend option does not work, needed to use .append

        print(f"The cards from the prior players are {prior_player_cards}.")
        print(f"The cards from the in play list are {in_play_cards}.")
    elif prior_players == 'n':
        pass



    print("What is the dealer's first card?")
    dealer_hand.append(deal_card('dealer'))
    print(dealer_hand)

    print("What is your first card?")
    player_hand.append(deal_card('player'))
    print("What is your second card?")
    player_hand.append(deal_card('player'))
    print(player_hand)

    in_play_cards.extend(dealer_hand)
    in_play_cards.extend(player_hand)

    print(in_play_cards)

    # to insure or to not insure? That is the question.
    insurance = input("Is dealer offering insurance? ")
    if insurance == 'y':
        insurance_check()

    # compare true count with index from illustrious18
    index_check()


    prior_players = input("Cards prior to your turn? or after your turn ('y' or 'n'): ")
    if prior_players == 'y':
        on_table = input("Type which cards were played from the other players not including the dealer? Separated by a space:\n").upper()
        prior_player_cards = on_table.split()
        for item in prior_player_cards:
            in_play_cards.append(prior_deal_card(item))

        print(f"The cards from the prior players are {prior_player_cards}.")
        print(f"The cards from the in play list are {in_play_cards}.")
    elif prior_players == 'n':
        pass

    dealers_turn = True

    print("What are the dealer's other cards?")
    while dealers_turn:
        # new_card = deal_card('dealer')
        new_cards = input("List cards: ").upper()
        # I cleared the prior player card list again.
        new_cards = new_cards.split()
        for item in new_cards:
            in_play_cards.append(prior_deal_card(item))
            dealer_hand.append(prior_deal_card(item))
        # I commented the following out because I'm using a different method of adding cards.
        # dealer_hand.append(new_card)
        # in_play_cards.extend(new_card)

        print(dealer_hand)
        print(in_play_cards)
        answer = input("Are there more cards? 'y' or 'n'\n")
        if answer == 'n':
            dealers_turn = False

    discarded_cards.extend(in_play_cards)

    clear()

    RunningCount()

    print(f"The running count is {running_count}")

    play_again = input("Is this a new shuffle? 'y' or 'n' ")
    print(f"The dealer's hand had {dealer_hand}")
    print(f"Your hand had {player_hand}")
    print(f"{discarded_cards}")
    print(f"The running count is {running_count}")
    if play_again == 'y':
        shuffle()
    print(f"The dealer's hand had {dealer_hand}")
    print(f"Your hand had {player_hand}")
    print(f"{discarded_cards}")
    print(f"The running count is {running_count}")

    input("This is a pause. Press enter to continue.")






