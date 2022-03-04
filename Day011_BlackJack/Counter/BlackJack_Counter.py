
##################### Code Below This Line #####################

import random
import os

def clear():
    os.system("cls || clear")

# STEP 0 - LIST ALL PLAYING CARDS FOR THE GAME
playing_cards = ('A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K')

# STEP 1 - ASSIGN CARD VALUES
def card_to_value(card_letter):
        if card_letter == 'A':
            return 11
        elif card_letter == 'J' or card_letter == 'Q' or card_letter == 'K':
            return 10
        else:
            return int(card_letter)

# STEP 2 - LIST THE AREAS OF THE GAME TABLE
deck_size = 6 # NUMBER OF DECKS USED

dealer_hand = [] # DEALERS CARDS ON THE TABLE
player_hand = [] # PLAYERS CARDS ON THE TABLE
prior_player_cards = [] # EVERYONE ELSES CARDS

in_play_cards = [] # ALL CARDS ON THE TABLE
discarded_cards = [] # CARDS DISCARDED TO THE SIDE

def remaining_decks():
    if len(discarded_cards) >= 52:
        decks_used = len(discarded_cards) / 52
        decks_left = deck_size - decks_used
        return decks_left
    else:
        return deck_size

running_count = [] # ALL VALUES BEING KEPT TRACK OF EITHER -1(Ace or 10 value card), 0(7 to 9 value card), or 1(2 to 6 value card)
true_count = sum(running_count) / remaining_decks() # currently fixing this true count is running count divided by remaining decks

# hand values are here just as a placeholder and a reminder of what we need to include in the program
dealer_hand_value = 0
player_hand_value = 0

# invalid input when cards are invalid or not matched to 'playing cards' above
invalid_input = "You did not provide a valid input. Please try again.\n"

# STEP 3 - DEAL THE CARDS and VERIFY CARDS are in the 'TUPLE' or 'LIST' and CALCULATE HAND VALUES
def deal_card():
    while deal_card:
        card = input(f"List card: ").upper()
        # This 'if' statement checks if the card is a valid card and 'returns' the card value (in uppercase if its a letter)
        if card in playing_cards:
            return card
        else:
            print("You did not provide a valid input. Please try again.\n")
            # this deal_card below was messing up code, since this is in a while loop, there was no need to return function with its name
            # deal_card(name)

def verify_card(card):
    while deal_card:
        # This 'if' statement checks if the card is a valid card and 'returns' the card value (in uppercase if its a letter)
        if card in playing_cards:
            return card
        # Else statement is temporary until later
        else:
            ## print("You did not provide a valid input. Please try again next time.\n")
            # return '0'
            break

def calculate_score(cards): # The "cards" below means a "list", dealer and player hands are lists, so they thats where they go.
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
    
    # loop_on = True
    
    while 11 in temp_cards and sum(temp_cards) > 21:
        if 11 in temp_cards and sum(temp_cards) > 21:
            temp_cards.remove(11)
            temp_cards.append(1)
        else:
            # loop_on = False
            pass
    
    else:
        pass
            
    # print(sum(temp_cards))
    # print(temp_cards)
    return sum(temp_cards)

# STEP 4 - SET VALUE FOR EACH CARD and FIND RUNNING COUNT and TRUE COUNT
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

def RunningCount():
    # RUNNING COUNT IS ALWAYS RESET SO WE USE GLOBAL
    # print("You are in the RunningCount Function.")
    global running_count
    running_count = []
    for card in discarded_cards:
        # print("We are in the for loop.")
        # print(f"{HiLo(card)}")
        running_count.append(HiLo(card))
    sum_of_running_count = sum(running_count)
    return sum_of_running_count
    # print(f"The running count is {sum_of_running_count}")

def TrueCount():
    card_stacks_gone = remaining_decks()
    # This is the true count that will decide what the play options will be based on
    true_count = sum(running_count) / card_stacks_gone
    return true_count
    # print(f"The true count is {true_count}")

# STEP 5 - DECIDE WHAT TO DO

def insurance_check(dealercard):
    if dealercard == 'A':
        index = 3
        if true_count >= index:
            return "TAKE INSURANCE!"
        else:
            return "NO INSURANCE!"
    
    # print("This is the illustrious18 check")
    # compare true count and illustrious18 index
	# if true count is higher than index, print ('take INSURANCE offer')

def index_check(score, dealercard): # 'score' is where the score of your hand goes
    index = 0
    check_on = True
    # check_on returns index of 2 if statement is True and there is a match, which is no good, otherwise, no return 
    while check_on:
        if score == 14 and dealercard == 10:
            index = 3
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and dealercard == 10 and true_count < 4:
            index = 0
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and dealercard == 9:
            index = 2
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and dealercard == 'A':
            index = 1
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        else:
            check_on = False
            break
            # continue 
            # this 'continue' caused the loop to return to the top of the while loop, causing an infinite loop.

    index_on = True
    # index_on returns index of 1 if there is a match else index of 0 if no match found
    while index_on:
        if score == 16 and dealercard == 10:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 15 and dealercard == 10:
            index = 4
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[0]) == 10 and dealercard == 5:
            index = 5
            if true_count >= index:
                return 4
            else:
                index_on = False
                break
        elif card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[0]) == 10 and dealercard == 6:
            index = 4
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 10 and dealercard == 10:
            index = 4
            if true_count >= index:
                return 4
            else:
                index_on = False
                break
        elif score == 12 and dealercard == 3:
            index = 2
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 12 and dealercard == 2:
            index = 3
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 11 and dealercard == 'A':
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                break
        elif score == 9 and dealercard == 2:
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                break
        elif score == 10 and dealercard == 'A':
            index = 4
            if true_count >= index:
                return 3
            else:
                index_on = False
                break
        elif score == 9 and dealercard == 7:
            index = 3
            if true_count >= index:
                return 3
            else:
                index_on = False
                break
        elif score == 16 and dealercard == 9:
            index = 5
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 13 and dealercard == 2:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 12 and dealercard == 4:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 12 and dealercard == 5:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 12 and dealercard == 6:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        elif score == 13 and dealercard == 3:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                break
        else:
            index_on = False
            break
            # continue
        index_on = False
    # if true_count >= index:
    #     return 0
    # else:
    #     return 0


 
    pass
    # compare the true count with the Illustrious18 count
    # Then return the print statement 'hit' or 'stand'
    # the shuffle function resets all global variables listed at the top of this program, use only if dealer shuffles

def player_tip():
    # TIPS are HIT, STAND, DOUBLE DOWN, SPLIT
    if index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 0:
        # REGULAR STRATEGY
        print("No match on Illus18. Use Basic Strategy.")
    elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 1:
        # STAND
        print("STAND is a choice.")
    elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 2:
        # HIT
        print("HIT is a choice.")
    elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 3:
        # DOUBLE DOWN
        print("DOUBLE DOWN is a choice.")
    elif index_check(score=player_hand_value, dealercard=dealer_hand[0]) == 4:
        # SPLIT
        print("SPLIT is a choice.")


# RESET ALL VALUES AND RUN THE PROGRAM AGAIN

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

# STEP 6 - ORGANIZE IF POSSIBLE

def show_hand_value():
    dealer_hand_value = calculate_score(dealer_hand)
    player_hand_value = calculate_score(player_hand)

    print(f"The dealer's score is {dealer_hand_value}")
    print(f"The player's score is {player_hand_value}")

def print_counts():
    print(f"The running count is {RunningCount()}.")
    print(f"The true count is {int(TrueCount())}.")

def welcomeMessage(): # This message should only include print statements
    clear()
    print(f"{remaining_decks()}")
    print("WELCOME TO BLACKJACK 15!\n")
    # printing the function, runs the function again. 
    # the functions running count 
    print_counts()
    # printing the list of running counts
    if sum(running_count) != 0:
        print(f"The running counts include: \n{running_count}")
    # print(f"The true count is {int(true_count)}.")
    if int(true_count) > 0:
        print(f"The cards in the discarded pile are: \n{discarded_cards}")

    print(player_hand)
    print(dealer_hand)


# use this variable as a switch at the end of the program, to restart or not

is_game_over = False

while not is_game_over:
    # break
    welcomeMessage()

    print("What is your first card?")
    player_hand.append(deal_card())
    print("What is your second card?")
    player_hand.append(deal_card())

    print("What is the dealer's first card?")
    dealer_hand.append(deal_card())

    # input("This is a pause. Press enter to continue.")
    clear()

    in_play_cards.extend(dealer_hand)
    in_play_cards.extend(player_hand)

    show_hand_value()

    # compare true count with index from illustrious18
    index_check(score=player_hand_value, dealercard=dealer_hand[0])

    print("What is your next card?")
    players_turn = True
    while players_turn:
        clear()
        if dealer_hand[0] == 'A': # to insure or to not insure? That is the question.
                print(insurance_check(dealer_hand[0]))
                # print("IT CHECKED.")
        
        print_counts()
        print(f"{dealer_hand} {calculate_score(dealer_hand)}")
        print(f"{player_hand} {calculate_score(player_hand)}")

        player_tip()
        new_cards = input("List cards: ").upper()
        if new_cards == 'D':
            players_turn = False
            # ALWAYS REMEMBER TO ADD A BREAK AFTER TURNING OFF A SWITCH 'dealers_turn = false'
            break
        elif new_cards not in playing_cards:
            continue
        new_cards = new_cards.split()
        for item in new_cards:
            in_play_cards.append(verify_card(item))
            player_hand.append(verify_card(item))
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
            if new_cards == 'D':
                players_turn = False
            new_cards = new_cards.split()
            for item in new_cards:
                in_play_cards.append(verify_card(item))
                player_hand.append(verify_card(item))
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


    # input("This is a pause. Press enter to continue.")
    clear()
    # prior_players = input("Any other cards on the table? ('y' or 'n'): ")
    # if prior_players == 'y':
    #     on_table = input("List cards not including the dealer or yourself. Separated by a space:\n").upper()
    #     prior_player_cards = on_table.split()
    #     for item in prior_player_cards:
    #         in_play_cards.append(verify_card(item))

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
        if new_cards == 'D':
            dealers_turn = False
            # ALWAYS REMEMBER TO ADD A BREAK AFTER TURNING OFF A SWITCH 'dealers_turn = false'
            break
        # I cleared the prior player card list again.
        new_cards = new_cards.split()
        # This is the real location of the "TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'"
        # if a non playing card character is entered, 'None' is appended to running_card list, which creates the error
        for item in new_cards:
            in_play_cards.append(verify_card(item))
            dealer_hand.append(verify_card(item))
        # I commented the following out because I'm using a different method of adding cards.
        # dealer_hand.append(new_card)
        # in_play_cards.extend(new_card)

    # input("This is a pause. Press enter to continue.")
    clear()
    discarded_cards.extend(in_play_cards)
    # clear the in_play_cards
    in_play_cards = []
    while None in discarded_cards: # This is suppose to remove the None ERROR
        if None in discarded_cards:
            discarded_cards.remove(None)
        else:
            pass    
    # print(discarded_cards)
    # input("This is a pause. Press enter to continue.")
    print_counts()

    check_shuffle = True

    while check_shuffle:
        play_again = input("Is this a new shuffle? \n'y' or 'n': ")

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

    clear()
    print_counts()
    print(f"The running counts include: \n{running_count}")

    # input("This is a pause. Press enter to continue.")




