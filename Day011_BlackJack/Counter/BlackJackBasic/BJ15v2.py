import random
import os
from BasicStrategyList import hard
from BasicStrategyList import soft
from BasicStrategyList import splits

def clear():
    os.system("cls || clear")

# STEP 0 - LIST THE AREAS OF THE GAME TABLE
deck_size = int(6) # NUMBER OF DECKS USED
dealer_hand = [] # DEALERS CARDS ON THE TABLE
player_hand = [] # PLAYERS CARDS ON THE TABLE
prior_player_cards = [] # EVERYONE ELSES CARDS
in_play_cards = [] # ALL CARDS ON THE TABLE
discarded_cards = [] # CARDS DISCARDED TO THE SIDE

# STEP 1 - LIST ALL PLAYING CARDS FOR THE GAME
playing_cards = ('A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K')

# STEP 1.1 - ASSIGN CARD VALUES
def card_to_value(card_letter):
        if card_letter == 'A':
            return 11
        elif card_letter == 'J' or card_letter == 'Q' or card_letter == 'K':
            return 10
        else:
            return int(card_letter)

# STEP 1.2 - VERIFY CARDS are in the 'TUPLE' or 'LIST' and CALCULATE the HAND VALUES
def verify_card(card):
    while True:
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

# STEP 2 - SET HiLo VALUE FOR EACH CARD and FIND RUNNING COUNT and TRUE COUNT
def remaining_decks():
    if len(discarded_cards) >= 52:
        decks_used = len(discarded_cards) / 52
        decks_left = deck_size - decks_used
        return int(decks_left)
    elif len(discarded_cards) >= 52:
        pass
    else:
        return int(deck_size)

running_count = [] # ALL VALUES BEING KEPT TRACK OF EITHER -1(Ace or 10 value card), 0(7 to 9 value card), or 1(2 to 6 value card)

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

######################### ILLUSTRIOUS18 VARIABLES NEED TO BE UPDATED #########################
# REPLACING BASIC PERF with PERFECT BASIC FUNCTION
def Illustrious18(score=calculate_score(player_hand)): # 'score' is where the score of your hand goes
    true_count = TrueCount()
    check_on = True
    # check_on returns index of 2 if statement is True and there is a match, which is no good, otherwise, no return 
    while check_on:
        if score == 14 and card_to_value(dealer_hand[0]) == 10:
            index = 3
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 10 and true_count < 4:
            index = 0
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 9:
            index = 2
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 'A':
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
        if score == 16 and card_to_value(dealer_hand[0]) == 10:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 10:
            index = 4
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 20 and card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[1]) == 10 and card_to_value(dealer_hand[0]) == 5:
            index = 5
            if true_count >= index:
                return 4
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 20 and card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[1]) == 10 and card_to_value(dealer_hand[0]) == 6:
            index = 4
            if true_count >= index:
                print("Return 1")
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 10 and card_to_value(dealer_hand[0]) == 10:
            index = 4
            if true_count >= index:
                return 4
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 3:
            index = 2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 2:
            index = 3
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 11 and card_to_value(dealer_hand[0]) == 'A':
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 9 and card_to_value(dealer_hand[0]) == 2:
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 10 and card_to_value(dealer_hand[0]) == 'A':
            index = 4
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 9 and card_to_value(dealer_hand[0]) == 7:
            index = 3
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 16 and card_to_value(dealer_hand[0]) == 9:
            index = 5
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 13 and card_to_value(dealer_hand[0]) == 2:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 4:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 5:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 6:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        elif score == 13 and card_to_value(dealer_hand[0]) == 3:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_hand, score=score)
                break
        else:
            index_on = False
            return perfect_basic(hand=player_hand, score=score)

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
    true_count = sum(running_count) / int(card_stacks_gone)
    return true_count
    # print(f"The true count is {true_count}")

true_count = TrueCount() # currently fixing this true count is running count divided by remaining decks

# STEP 3 - PREPARE ACTIONS


def basic_hard(score):
    index_on = True
    # index_on returns index of 1 if there is a match else index of 0 if no match found
    # print("REACHED BASIC")
    while index_on:
        if score <= 8:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
            elif (2 <= card_to_value(dealer_hand[0]) <= 10):
                return 2
            else:
                return 2
        elif score == 9:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
            elif (3 <= card_to_value(dealer_hand[0]) <= 6):
                return 3
            else:
                return 2
        elif score == 10:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
            elif (2 <= card_to_value(dealer_hand[0]) <= 9):
                return 3
            else:
                return 2
        elif score == 11:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 3
            elif (2 <= card_to_value(dealer_hand[0]) <= 10):
                return 3
            else:
                return 3
        elif score == 12:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
            elif (4 <= card_to_value(dealer_hand[0]) <= 6):
                return 1
            else:
                return 2
        elif score == 13:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
            elif (2 <= card_to_value(dealer_hand[0]) <= 6):
                return 1
            else:
                return 2
        elif score == 14:
            # print("REACHED 14")
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
                else:
                    pass
            elif (2 <= card_to_value(dealer_hand[0]) <= 6):
                return 1
            else:
                # print("REACHED 7")
                return 2
        elif score == 15:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
            elif (2 <= card_to_value(dealer_hand[0]) <= 6):
                return 1
            else:
                return 2
        elif score == 16:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    return 2
            elif (2 <= card_to_value(dealer_hand[0]) <= 6):
                return 1
            else:
                return 2
        elif score >= 17:
            if card_to_value(dealer_hand[0]) == 11:
                if dealer_hand[0] == 'A':
                    # WE CAN REACH HERE WHEN PLAYER HAS SCORE 20 and DEALER HAS Ace
                    return 1
            elif (2 <= card_to_value(dealer_hand[0]) <= 10):
                return 1
            else:
                return 1
        else:
            # print("LINE 237")
            index_on = False
            break

def basic_soft(score):
    index_on = True
    # index_on returns index of 1 if there is a match else index of 0 if no match found
    # print("REACHED BASIC")
    while index_on:
        # print("ENTERED SOFT")
        if 'A' in player_hand and (len(player_hand) == 2):
            if score == 13:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return 2
                elif (5 <= card_to_value(dealer_hand[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 14:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return 2
                elif (5 <= card_to_value(dealer_hand[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 15:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return 2
                elif (4 <= card_to_value(dealer_hand[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 16:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return 2
                elif (4 <= card_to_value(dealer_hand[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 17:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return 2
                elif (3 <= card_to_value(dealer_hand[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 18:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return 2
                elif (2 <= card_to_value(dealer_hand[0]) <= 6):
                    return 3
                elif (7 <= card_to_value(dealer_hand[0]) <= 8):
                    return 1
                else:
                    return 2
            elif score == 19:
                # print("REACHED 14")
                if card_to_value(dealer_hand[0]) == 11:
                    print("INSIDE")
                    if dealer_hand[0] == 'A':
                        return 1
                elif (2 <= card_to_value(dealer_hand[0]) <= 5):
                    return 1
                elif (card_to_value(dealer_hand[0]) == 6):
                    return 3                    
                else:
                    return 1
            elif score == 20:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return 1
                elif (2 <= card_to_value(dealer_hand[0]) <= 10):
                    return 1
                else:
                    return 1
            else:
                # print("ELSE of SOFT - Line 319")
                index_on = False
                return basic_hard(score)
        else:
            return basic_hard(score)

def basic_splits(score):
    index_on = True
    # index_on returns index of 1 if there is a match else index of 0 if no match found
    # print("REACHED BASIC")
    while index_on:
        # print("ENTERED SOFT")
        if (len(player_hand) == 2):
            if score == 4:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return basic_hard(score)
                elif 2 <= card_to_value(dealer_hand[0]) <= 3:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                elif 2 <= card_to_value(dealer_hand[0]) <= 3:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 6:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return basic_hard(score)
                elif 2 <= card_to_value(dealer_hand[0]) <= 3:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                elif 2 <= card_to_value(dealer_hand[0]) <= 3:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 8:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return basic_hard(score)
                elif 5 <= card_to_value(dealer_hand[0]) <= 6:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                else:
                    return basic_hard(score)
            elif score == 10:
                return basic_hard(score)
            elif score == 12:
                if card_to_value(player_hand[0]) == 11:
                    return 4
                elif card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return basic_hard(score)
                elif card_to_value(dealer_hand[0]) == 2:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                elif 3 <= card_to_value(dealer_hand[0]) <= 6:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 14:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return basic_hard(score)
                elif 2 <= card_to_value(dealer_hand[0]) <= 7:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 16:
                return 4
            elif score == 18:
                if card_to_value(dealer_hand[0]) == 11:
                    if dealer_hand[0] == 'A':
                        return basic_hard(score)
                elif 2 <= card_to_value(dealer_hand[0]) <= 6:
                    return 4
                elif 8 <= card_to_value(dealer_hand[0]) <= 9:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 20:
                return basic_hard(score)
        else:
            return basic_hard(score)

def basic_perf(score):
    if len(player_hand) >= 2:
        if player_hand[0] == player_hand[1]:
            return basic_splits(score)
        elif 'A' in player_hand:
            return basic_soft(score)
        else:
            return basic_hard(score)

def Illustrious18(score): # 'score' is where the score of your hand goes
    true_count = TrueCount()
    check_on = True
    # check_on returns index of 2 if statement is True and there is a match, which is no good, otherwise, no return 
    while check_on:
        if score == 14 and card_to_value(dealer_hand[0]) == 10:
            index = 3
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 10 and true_count < 4:
            index = 0
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 9:
            index = 2
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 'A':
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
        if score == 16 and card_to_value(dealer_hand[0]) == 10:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 15 and card_to_value(dealer_hand[0]) == 10:
            index = 4
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 20 and card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[1]) == 10 and card_to_value(dealer_hand[0]) == 5:
            index = 5
            if true_count >= index:
                return 4
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 20 and card_to_value(player_hand[0]) == 10 and card_to_value(player_hand[1]) == 10 and card_to_value(dealer_hand[0]) == 6:
            index = 4
            if true_count >= index:
                print("Return 1")
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 10 and card_to_value(dealer_hand[0]) == 10:
            index = 4
            if true_count >= index:
                return 4
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 3:
            index = 2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 2:
            index = 3
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 11 and card_to_value(dealer_hand[0]) == 'A':
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 9 and card_to_value(dealer_hand[0]) == 2:
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 10 and card_to_value(dealer_hand[0]) == 'A':
            index = 4
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 9 and card_to_value(dealer_hand[0]) == 7:
            index = 3
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 16 and card_to_value(dealer_hand[0]) == 9:
            index = 5
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 13 and card_to_value(dealer_hand[0]) == 2:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 4:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 5:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and card_to_value(dealer_hand[0]) == 6:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 13 and card_to_value(dealer_hand[0]) == 3:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        else:
            index_on = False
            return basic_perf(score)

def player_tip(strategy):
    if len(player_hand) == 0:
        print("NO TIPS")
    # TIPS are HIT, STAND, DOUBLE DOWN, SPLIT
    elif strategy(score=calculate_score(player_hand)) == 0:
        # REGULAR STRATEGY
        print("Bad Hand. HIT it out. ")
    elif strategy(score=calculate_score(player_hand)) == 1:
        # STAND
        print("STAND.")
    elif strategy(score=calculate_score(player_hand)) == 2:
        # HIT
        print("HIT.")
    elif strategy(score=calculate_score(player_hand)) == 3:
        # DOUBLE DOWN
        print("DOUBLE DOWN.")
    elif strategy(score=calculate_score(player_hand)) == 4:
        # SPLIT
        print("SPLIT.")
    elif strategy(score=calculate_score(player_hand)) == None:
        # REGULAR STRATEGY
        print("Program returned 'None' check code the code for ERRORs.")
    print(f"The DEALER's HaNd is {dealer_hand}")

def perfect_basic(hand, score, d_hand):
    if len(hand) == 2:
        if hand[0] == hand[1]:
            for i in splits:
                if i['player hand'] == hand:
                    print(f"The choice for double {player_hand[0]} is to {i['response']}")
                    return i['response']
        elif 'A' in hand:
            for i in soft:
                if i['player hand'] == hand:
                    print(f"The choice for a SOFT {score} is to {i['response']}")
                    return i['response']         
                elif score == 21:
                    return "BLACKJACK!"   
        else:
            for i in hard:
                if i['score'] == score and i['dealer hand'] == d_hand:
                    print(f"The choice for a HARD {score} is to {i['response']}")
                    return i['response']
                elif score < 8:
                    if 8 == i['score']:
                        print(f"The choice for a {score} is to {i['response']}")
                        return i['response']
                elif score > 17:
                    if 17 == i['score']:
                        print(f"The choice for a {score} is to {i['response']}")
                        return i['response']
    elif 'A' not in hand and len(hand) >= 2:
        print("NO Ace with 3 cards")
        for i in hard:
            if i['score'] == score:
                print(f"The choice for a HARD {score} is to {i['response']}")
                return i['response']
            elif score < 8:
                if 8 == i['score']:
                    print(f"The choice for a {score} is to {i['response']}")
                    return i['response']
            elif score > 17:
                if 17 == i['score']:
                    print(f"The choice for a {score} is to {i['response']}")
                    return i['response']
    else:
        print("ON TOWARDS PERF")
        return player_tip(basic_perf)            


def print_counts():
    print(f"The running count is: {RunningCount()}")
    print(f"The true count is: {int(TrueCount())}")
    

# STEP 4 - DEAL OUT CARDS

def dealers_turn():
    global player_hand
    global dealer_hand
    global in_play_cards

    dealers_turn = True
    while dealers_turn:
        clear()
        print(f"{dealer_hand} {calculate_score(dealer_hand)}")
        new_cards = input("Dealer cards: ").upper()
        if new_cards == 'D':
            dealers_turn = False
            # ALWAYS REMEMBER TO ADD A BREAK AFTER TURNING OFF A SWITCH, SUCH AS 'dealers_turn = false'
            break
        elif new_cards not in playing_cards:
            continue
        new_cards = new_cards.split()
        for item in new_cards:
            dealer_hand.append(verify_card(item))
        RunningCount()
        if calculate_score(dealer_hand) == 21:
            dealers_turn = False
            print(f"Dealer has {calculate_score(dealer_hand)}")
        elif calculate_score(dealer_hand) > 21:
            dealers_turn = False
            print(f"You BUSTED! Score is: {calculate_score(dealer_hand)}")
        else:
            continue

def players_turn():
    global player_hand
    global dealer_hand
    global in_play_cards

    players_turn = True
    while players_turn:
        clear()
        print(f"{player_hand} {calculate_score(player_hand)}")
        # player_tip(Illustrious18)
        if len(player_hand) >= 2:
            perfect_basic(hand=player_hand, score=calculate_score(player_hand))
        new_cards = input("Player cards: ").upper()
        if new_cards == 'D':
            players_turn = False
            # ALWAYS REMEMBER TO ADD A BREAK AFTER TURNING OFF A SWITCH, SUCH AS 'dealers_turn = false'
            break
        elif new_cards not in playing_cards:
            continue
        new_cards = new_cards.split()
        for item in new_cards:
            player_hand.append(verify_card(item))
        
        RunningCount()
        if calculate_score(player_hand) == 21:
            players_turn = False
            print(f"You have {calculate_score(player_hand)}")
        elif calculate_score(player_hand) > 21:
            players_turn = False
            print(f"You BUSTED! Score is: {calculate_score(player_hand)}")
        else:
            continue

def count_turn():
    global player_hand
    global dealer_hand
    global in_play_cards

    count_turn = True

    while count_turn:
        clear()
        print(f"{discarded_cards}")
        print(f"{len(discarded_cards)}")
        print_counts()
        print("What are the cards on the table?")
        new_cards = input("List cards: ").upper()
        if new_cards == 'D':
            count_turn = False
            break
        new_cards = new_cards.split()
        for item in new_cards:
            in_play_cards.append(verify_card(item))
        discarded_cards.extend(in_play_cards)
        in_play_cards = []
        while None in discarded_cards: # This is suppose to remove the None ERROR
            if None in discarded_cards:
                discarded_cards.remove(None)
            else:
                pass    
        # input("Press enter to continue.")

def more_cards():
    global player_hand
    global dealer_hand
    global in_play_cards

    count_turn = True

    while count_turn:
        clear()
        print(f"Dealer's cards: {dealer_hand} {calculate_score(dealer_hand)}")
        print(f"Your cards: {player_hand} {calculate_score(player_hand)}")        
        print("Add other cards?")
        new_cards = input("List cards: ").upper()
        if new_cards == 'D':
            count_turn = False
            break
        new_cards = new_cards.split()
        for item in new_cards:
            in_play_cards.append(verify_card(item))
        discarded_cards.extend(in_play_cards)
        in_play_cards = []
        while None in discarded_cards: # This is suppose to remove the None ERROR
            if None in discarded_cards:
                discarded_cards.remove(None)
            else:
                pass    
        # input("Press enter to continue.")

def deal_cards():
    # BEFORE
    # card = random.choice(deck_in_play).pop()
    # AFTER
    # card = deck_in_play.pop(random.randint(0, len(deck_in_play) - 1))

    # FINITE SIZE DECK if used then switch to FINITE WHILE LOOP
    # random.shuffle(deck_in_play)
    # card = deck_in_play.pop(len(deck_in_play) - 1)

    # INFINITE SIZE DECK if used then switch to INFINITE WHILE LOOP
    card = random.choice(playing_cards)
    if card == 'J' or card == 'Q' or card == 'K':
        card = '10'

    # print(f"THE POPPED CARD IS: {card}")
    discarded_cards.append(card)
    return card

def both_hands():
    for _ in range(2):
        player_hand.append(deal_cards())

    if 'A' in player_hand:
        if 'A' != player_hand[0]:
            card = player_hand.pop(0)
            # extend made ['10', 'A'] into ['A', '1', '0']
            # player_hand.extend(card)
            player_hand.append(card)

    for _ in range(1):
        dealer_hand.append(deal_cards())
#### GAME STARTS AFTER THIS LINE ####

game_over = False

while not game_over:
    # ENABLE FOR CUSTOM HANDS
    # dealers_turn()
    # players_turn()
    clear()
    both_hands()
    print(dealer_hand)
    print(player_hand)
    # print(perfect_basic(hand=player_hand, score=calculate_score(player_hand)))
    
    choice = input("What would you like to do? \nSTAND is '1', HIT is '2', DOUBLE DOWN is '3', SPLIT is '4'\n")
    if choice == '1':
        choice = 'STAND'
    elif choice == '2':
        choice = 'HIT'
    elif choice == '3':
        choice = 'DOUBLE DOWN'
    elif choice == '4':
        choice = 'SPLIT'
    else:
        choice = choice.upper()

    if calculate_score(player_hand) == 21:
        input('You have Blackjack!')
    elif choice == perfect_basic(hand=player_hand, score=calculate_score(player_hand), d_hand=dealer_hand):
        input("GOOD JOB!")
    else:
        print("AIN'T NO WIN!")
        input("Try again!")

    dealer_hand = []
    player_hand = []
    # check_shuffle = True

    # while check_shuffle:
    #     play_again = input("new round? \n'y' or 'n': ").lower()

    #     if play_again == 'n':
    #         dealer_hand = []
    #         player_hand = []
    #         game_over = True
    #         break
    #     else:
    #         check_shuffle = False
    #         dealer_hand = []
    #         player_hand = []
    #         break

# input("PAUSE.")