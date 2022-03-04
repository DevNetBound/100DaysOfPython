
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

invalid_input = "You did not provide a valid input. Please try again.\n"

# This is the size of the deck, change as needed.
deck_size = 6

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

# This is the running count, it reflects the 'discarded_cards' list
# Do NOT directly print this variable, call function RunningCount() for correct result.
running_count = []

# This is the true count that will decide what the play options will be based on
true_count = sum(running_count) / deck_size

dealer_hand_value = 0
player_hand_value = 0

# The clear() function clears the screen, so it won't be cluttered.
def clear():
    os.system("cls || clear")

def decker():
    if len(discarded_cards) >= 52:
        decks_used = len(discarded_cards) // 52
        decks_left = deck_size - decks_used
        return decks_left
    else:
        return deck_size



# setting value for each card
def HiLo(card_name):
    # print("You are checking the value of a card.")
    if card_name == '2' or card_name == '3' or card_name == '4' or card_name == '5' or card_name == '6':
        count = 1
        return count
    # This is the REAL location of the "TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'"
    # if a non playing card character is entered, 'None' is returned as the count, which creates the error
    # I added 'or card_name == '0' to correct the error.
    elif card_name == '7' or card_name == '8' or card_name == '9' or card_name == '0':
        count = 0
        return count
    elif card_name == 'A' or card_name == '10' or card_name == 'J' or card_name == 'Q' or card_name == 'K':
        count = -1
        return count
    else:
        pass


# this function globally edits the running count variable above.
def RunningCount():
    # created temp sum of running account
    global running_count
    running_count = []
    for card in discarded_cards:
        running_count.append(HiLo(card))
    sum_of_running_count = sum(running_count)
    return sum_of_running_count
    # print(f"The running count is {sum_of_running_count}")

# def resetRunningCount():
#     global running_count
#     running_count = 0

# this function outputs the true count, and also globally modifies 'true_count' variable from the top of this program
def TrueCount():
    global true_count
    deckAmount = decker()
    # This is the true count that will decide what the play options will be based on
    true_count = sum(running_count) / deckAmount
    return true_count
    # print(f"The true count is {true_count}")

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
            return '0'
            ## break

def other_card_check(card):
    pass

def insurance_check(dealercard):
    if dealercard == 'A':
        index = 3
        if true_count >= index:
            return "Take Insurance!"
        else:
            return "No Insurance!"
    
    print("This is the illustrious18 check")
    # compare true count and illustrious18 index
	# if true count is higher than index, print ('take INSURANCE offer')

def card_to_value(card_letter):
        if card_letter == 'A':
            return 11
        elif card_letter == 'J' or card_letter == 'Q' or card_letter == 'K':
            return 10
        else:
            return int(card_letter)

def index_check(score, dealercard):
    index = 0
    check_on = True
    while check_on:
        if score == 14 and dealercard == 10:
            index = 3
            if true_count >= index:
                return 2
            else:
                check_on = False
        elif score == 15 and dealercard == 10 and true_count < 4:
            index = 0
            if true_count >= index:
                return 2
            else:
                check_on = False
        elif score == 15 and dealercard == 9:
            index = 2
            if true_count >= index:
                return 2
            else:
                check_on = False
        elif score == 15 and dealercard == 'A':
            index = 1
            if true_count >= index:
                return 2
            else:
                check_on = False
        else:
            check_on = False
            # continue 
            # this 'continue' caused the loop to return to the top of the while loop, causing an infinite loop.

    index_on = True
    while index_on:
        if score == 16 and dealercard == 10:
            index = 0
        elif score == 15 and dealercard == 10:
            index = 4
        elif card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[0]) == 10 and dealercard == 5:
            index = 5
        elif card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[0]) == 10 and dealercard == 6:
            index = 4
        if score == 10 and dealercard == 10:
            index = 4
        elif score == 12 and dealercard == 3:
            index = 2
        elif score == 12 and dealercard == 2:
            index = 3
        elif score == 11 and dealercard == 'A':
            index = 1
        elif score == 9 and dealercard == 2:
            index = 1
        elif score == 10 and dealercard == 'A':
            index = 4
        elif score == 9 and dealercard == 7:
            index = 3
        elif score == 16 and dealercard == 9:
            index = 5
        elif score == 13 and dealercard == 2:
            index = -1
        elif score == 12 and dealercard == 4:
            index = 0
        elif score == 12 and dealercard == 5:
            index = -2
        elif score == 12 and dealercard == 6:
            index = -1
        elif score == 13 and dealercard == 3:
            index = -2
        else:
            index_on = False
            # continue
        index_on = False
    if true_count >= index:
        return 1
        # print(f"True Count is {true_count}")
        # print(f"The index is {index}")
    else:
        # print("Choose the option to 'Stand'.")
        return 0
        # print(f"True Count is {true_count}")
        # print(f"The index is {index}")

 
    pass
    # compare the true count with the Illustrious18 count
    # Then return the print statement 'hit' or 'stand'
    # the shuffle function resets all global variables listed at the top of this program, use only if dealer shuffles

def shuffle():
    # I added the prior player cards because it messed up true count later after shuffle.
    global prior_player_cards
    global dealer_hand
    global player_hand
    global discarded_cards
    global running_count
    global true_count
    prior_player_cards = []
    dealer_hand = []
    player_hand = []
    discarded_cards = []
    running_count = []
    true_count = sum(running_count) / deck_size

def player_tip():
    if index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 1:
        index_check(score=player_hand_value, dealercard=dealer_hand[0])
        print("Follow the basic strategy.")
        print(TrueCount())
    # elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 2:
    #     print("Choose the option to 'Split or Hit. NO SURRENDER!'.")
    elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 0:
        print("Choose the option to 'Stand'.")

def game_status():
    end_game = False
    print("You are choosing to end or continue program.")
    while not end_game:
        answer = input("Are you still playing? \n'y' or 'n': ").lower()
        if answer == 'n':
            return True
        elif answer == 'y':
            return False 
        else:
            print("You did not provide a valid input. Please try again.\n")

# The "cards" below means a "list", dealer and player hands are lists, so they thats where they go.
def calculate_score(cards):
    temp_cards = []
    # created temp object for 'cards' so original card lists are not changed or altered.
    temp_cards.extend(cards)
    # print(f"{temp_cards}")
    # input("You are inside the function. Press enter to continue.")
    # turns strings into integers for adding up counts
    for i in range(len(temp_cards)):
        if temp_cards[i] == 'A':
            temp_cards[i] = 11
        elif temp_cards[i] == 'J' or temp_cards[i] == 'Q' or temp_cards[i] == 'K':
            temp_cards[i] = 10
        else:
            temp_cards[i] = int(temp_cards[i])
    
    #    if 11 in cards and 10 in cards and len(cards) == 2:
    if sum(temp_cards) == 21 and len(temp_cards) == 2:
        return 21
    
    loop_on = True
    
    while 11 in temp_cards and sum(temp_cards) > 21:
        if 11 in temp_cards and sum(temp_cards) > 21:
            temp_cards.remove(11)
            temp_cards.append(1)
        else:
            loop_on == False
    
    else:
        pass
            
    print(sum(temp_cards))
    print(temp_cards)
    return sum(temp_cards)

# use this variable as a switch at the end of the program, to restart or not
is_game_over = False

while not is_game_over:

    clear()
    print(f"{decker()}")
    print("WELCOME TO BLACKJACK 15!\n")
    # printing the function, runs the function again. 
    # the functions running count 
    print(f"The running count is {RunningCount()}.")
    print(f"The true count is {int(TrueCount())}.")
    # printing the list of running counts
    if sum(running_count) != 0:
        print(f"The running counts include: \n{running_count}")
    # print(f"The true count is {int(true_count)}.")
    if int(true_count) > 0:
        print(f"The cards in the discarded pile are: \n{discarded_cards}")

    print(player_hand)
    print(dealer_hand)

    
    # prior_players = input("Any other cards on the table, \nbesides yours and dealers? ('y' or 'n'): ")
    # if prior_players == 'y':
    #     on_table = input("List cards not including the dealer or yourself. Separated by a space:\n").upper()
    #     prior_player_cards = on_table.split()
    #     for item in prior_player_cards:
    #         in_play_cards.append(prior_deal_card(item))
    #     # print(in_play_cards)
    #     # the .remove option does not remove all the duplicates for some reason
    #     # for item in in_play_cards:
    #     #     in_play_cards.remove(0)
    #     # will re-visit this at a later date
    #     # update: the .extend option does not work, needed to use .append

    #     print(f"The cards from the prior players are {prior_player_cards}.")
    #     print(f"The cards from the in play list are {in_play_cards}.")
    # elif prior_players == 'n':
    #     pass


    # clear()

    print("What is your first card?")
    player_hand.append(deal_card('player'))
    print("What is your second card?")
    player_hand.append(deal_card('player'))
    # print(player_hand)

    print("What is the dealer's first card?")
    dealer_hand.append(deal_card('dealer'))
    # print(dealer_hand)



    in_play_cards.extend(dealer_hand)
    in_play_cards.extend(player_hand)

    dealer_hand_value = calculate_score(dealer_hand)
    player_hand_value = calculate_score(player_hand)

    # input("This is a pause. Press enter to continue.")

    # print(in_play_cards)
    
    # input("This is a pause. Press enter to continue.")

    clear()
    # to insure or to not insure? That is the question.
    # print(f"THE DEALER'S CARD IS {dealer_hand[0]}.")
    if dealer_hand[0] == 'A':
        ## insurance = input("The dealer's top card is an 'Ace'. \nIs dealer offering insurance? ").lower()
        ## if insurance == 'y':
        # if 'A' is first card then dealer always offers insurance
            print(insurance_check(dealer_hand[0]))
            input("This is a pause. Press enter to continue.")
            # print("IT CHECKED.")

    print(f"The dealer's score is {dealer_hand_value}")
    print(f"The player's score is {player_hand_value}")
    # print(f"{TrueCount()}")
    # print(f"{RunningCount()}")
    # resetRunningCount()
    # print(f"The running count is {int(running_count)}.")
    # print(f"The true count is {int(true_count)}.")

    # compare true count with index from illustrious18
    index_check(score=player_hand_value, dealercard=dealer_hand[0])

    print("What is your next card?")
    players_turn = True
    while players_turn:
        clear()
        print(player_hand)
        print(dealer_hand)
        player_tip()
        new_cards = input("List cards: ").upper()
        if new_cards == 'DD':
            players_turn = False
        new_cards = new_cards.split()
        for item in new_cards:
            in_play_cards.append(prior_deal_card(item))
            player_hand.append(prior_deal_card(item))
            # add in play to discarded then empty, rinse and repeat, until 21 etc.
            discarded_cards.extend(in_play_cards)
            # clear in_play_cards
            in_play_cards = []
            RunningCount()
        # orginally it was just "> 21" now its ">= 21" to avoid loops and avoid freeze up
        if calculate_score(player_hand) >= 21:
            players_turn = False
        elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 1:
            player_tip()
            # index_check(score=player_hand_value, dealercard=dealer_hand[0])
            # print("Follow the basic strategy.")
            # print(TrueCount())
            # print(in_play_cards)
            # print(running_count)
            # print(discarded_cards)
            # print("CHECKED!")
            pass
        # this is a new line of code
        elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 0:
            player_tip()
            new_cards = input("List cards: ").upper()
            if new_cards == 'DD':
                players_turn = False
            new_cards = new_cards.split()
            for item in new_cards:
                in_play_cards.append(prior_deal_card(item))
                player_hand.append(prior_deal_card(item))
                # add in play to discarded then empty, rinse and repeat, until 21 etc.
                discarded_cards.extend(in_play_cards)
                # clear in_play_cards
                in_play_cards = []
                RunningCount()
                # answer = input("Are there more cards? \n'y' or 'n': ")
                # if answer == 'y':
                #     pass
        else:
            players_turn = False
    # print(calculate_score(player_hand))
    # print(f'The number is {index_check(score=player_hand_value, dealercard=dealer_hand[0])}')


    # input("This is a pause. Press enter to continue.")

    clear()
    # prior_players = input("Any other cards on the table? ('y' or 'n'): ")
    # if prior_players == 'y':
    #     on_table = input("List cards not including the dealer or yourself. Separated by a space:\n").upper()
    #     prior_player_cards = on_table.split()
    #     for item in prior_player_cards:
    #         in_play_cards.append(prior_deal_card(item))

    #     print(f"The cards from the prior players are {prior_player_cards}.")
    #     print(f"The cards from the in play list are {in_play_cards}.")
    # elif prior_players == 'n':
    #     pass

    dealers_turn = True

    print("What are the dealer's other cards?")
    while dealers_turn:
        # new_card = deal_card('dealer')
        # This is the part of the REAL location of the "TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'"
        # if a non playing card character is entered, 'None' is appended to running_card list, which creates the error
        new_cards = input("List cards: ").upper()
        if new_cards == 'DD':
            dealers_turn = False
        # I cleared the prior player card list again.
        new_cards = new_cards.split()
        # This is the real location of the "TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'"
        # if a non playing card character is entered, 'None' is appended to running_card list, which creates the error
        for item in new_cards:
            in_play_cards.append(prior_deal_card(item))
            dealer_hand.append(prior_deal_card(item))
        # I commented the following out because I'm using a different method of adding cards.
        # dealer_hand.append(new_card)
        # in_play_cards.extend(new_card)

        # print(dealer_hand)
        # print(in_play_cards)
        # answer = input("Are there more cards? \n'y' or 'n': ")
        # if answer == 'y':
        #     pass
        # else:
        #     dealers_turn = False
    # input("This is a pause. Press enter to continue.")
    clear()
    discarded_cards.extend(in_play_cards)
    # clear in_play_cards
    in_play_cards = []

    # print(f"The cards in the discarded pile are: \n{discarded_cards}")

    # input("This is a pause. Press enter to continue.")
    clear()


    print(f"The running count is {RunningCount()}.")
    print(f"The true count is {int(TrueCount())}.")


    # RunningCount()
    # TrueCount()

    check_shuffle = True

    while check_shuffle:
        play_again = input("Is this a new shuffle? \n'y' or 'n': ")
        # print(f"The dealer's hand had {dealer_hand}")
        # print(f"Your hand had {player_hand}")
        # print(f"The cards in the discarded pile are {discarded_cards}")
        # print(f"The running count is {running_count}")
        if play_again == 'y':
            check_shuffle = False
            shuffle()
            print("The deck was shuffled.")
        # commented out elif for faster click through of the program.
        # elif play_again == 'n':
        else:
            check_shuffle = False
            # needed to clear hands before starting next deal out
            dealer_hand = []
            player_hand = []
            print("The deck was not shuffled.")
            # is_game_over = game_status()
        # else:
        #     print(invalid_input.upper())
        # print(f"The dealer's hand had {dealer_hand}")
        # print(f"Your hand had {player_hand}")
        # print(f"The cards in the discarded pile are {discarded_cards}")
        # print(f"The running count is {running_count}")
    clear()
    print(f"The running count is {int(RunningCount())}.")
    print(f"The true count is {int(TrueCount())}.")
    print(f"The running counts include: \n{running_count}")
    # print(f"The true count is {int(true_count)}.")
    # input("This is a pause. Press enter to continue.")






