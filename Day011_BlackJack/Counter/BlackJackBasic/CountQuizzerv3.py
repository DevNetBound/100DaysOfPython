
##################### Code Below This Line #####################

import random 
import os

def clear():
    os.system("cls || clear")


# STEP 0 - LIST THE AREAS OF THE GAME TABLE
deck_size = int(6) # NUMBER OF DECKS USED
dealer_hand = [] # DEALERS CARDS ON THE TABLE
player_hand = [] # PLAYERS CARDS ON THE TABLE
discarded_cards = []
running_count = [] # ALL VALUES BEING KEPT TRACK OF EITHER -1(Ace or 10 value card), 0(7 to 9 value card), or 1(2 to 6 value card)

# STEP 1 - LIST ALL PLAYING CARDS FOR THE GAME "This is a 'TUPLE' TUPLES ARE UNEDITABLE."
playing_cards = ('A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K')
playing_cards = ('A', '02', '03', '04', '05', '06', '07', '08', '09', '10')

# CREATE THE DEALER'S DECK 
deck_in_play = []
# multiply by '4' because there are 4 suites in a deck of 52, remember! hearts, clubs, diamonds, spades! "13cards *4* deck_size"
deck_in_play.extend(playing_cards *4* deck_size)

# STEP 2 - ASSIGN CARD VALUES
def card_to_value(card_letter):
        if card_letter == 'A':
            return 11
        elif card_letter == 'J' or card_letter == 'Q' or card_letter == 'K':
            return 10
        else:
            return int(card_letter)
    # MAKING A DICTIONARY IN FUTURE WILL USE LESS CODE

# STEP 3 - CALCULATE the HAND VALUES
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
        print(card_name)
        return 696969696969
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
        # print(card)
    sum_of_running_count = sum(running_count)
    return sum_of_running_count
    # print(f"The running count is {sum_of_running_count}")

def remaining_decks():
    if len(discarded_cards) >= 52:
        decks_used = len(discarded_cards) / 52
        decks_left = deck_size - decks_used
        return int(decks_left)
    elif len(discarded_cards) >= 52:
        pass
    else:
        return int(deck_size)
def TrueCount():
    card_stacks_gone = remaining_decks()
    # This is the true count that will decide what the play options will be based on
    true_count = sum(running_count) / int(card_stacks_gone)
    return true_count
    # print(f"The true count is {true_count}")

true_count = TrueCount() # currently fixing this true count is running count divided by remaining decks

# STEP 5 - DECIDE WHAT TO DO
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
                    print("If DoubleAfterSplit offered then: ")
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
                    print("If DoubleAfterSplit offered then: ")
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
                    print("If DoubleAfterSplit offered then: ")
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
                    print("If DoubleAfterSplit offered then: ")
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

# STEP 6 - ORGANIZE IF POSSIBLE
def player_tip(strategy):
    if len(player_hand) == 0:
        print("NO TIPS")
    # TIPS are HIT, STAND, DOUBLE DOWN, SPLIT
    elif strategy(score=calculate_score(player_hand)) == 0:
        # REGULAR STRATEGY
        print("Bad Hand. HIT. ")
    elif strategy(score=calculate_score(player_hand)) == 1:
        # STAND
        print("STAND")
        return 'STAND'
    elif strategy(score=calculate_score(player_hand)) == 2:
        # HIT
        print("HIT")
        return 'HIT'
    elif strategy(score=calculate_score(player_hand)) == 3:
        # DOUBLE DOWN
        print("DOUBLE DOWN")
        return 'DOUBLE DOWN'
    elif strategy(score=calculate_score(player_hand)) == 4:
        # SPLIT
        print("SPLIT")
        return 'SPLIT'
    elif strategy(score=calculate_score(player_hand)) == None:
        # REGULAR STRATEGY
        print("None matched. Use Basic Strategy.")

# CREATE THE DEALER'S DECK 
deck_in_play = []
# multiply by '4' because there are 4 suites in a deck of 52, remember! hearts, clubs, diamonds, spades! "13cards *4* deck_size"
deck_in_play.extend(playing_cards *4* deck_size)

# ALLOW A RANDOM CARD TO BE PULLED FROM DECK 'the .pop() function makes it realistic, because the card is removed from list after pulled'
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

# LET PLAYER MAKE A CHOICE
def decision():
    global response
    response = input("Type 'stop' to end game. \nThe choices are: STAND/HIT/DOUBLE DOWN/SPLIT: \n").lower()
    if response == 'st' or response == 'stand':
        return 1
    elif response == 'h' or response == 'hit':
        return 2
    elif response == 'dd' or response == 'double':
        return 3
    elif response == 'spl' or response == 'split':
        return 4
    elif response == 'stop':
        return 0
    else:
        print("Invalid.")

hard = []
soft = []
splits = []

def dictionary_parser(i_list, i_score, i_playerHand, i_dealerHand, i_response):
    global hard
    global soft
    global splits

    basicDict = {
        'score': i_score,
        'player hand': i_playerHand,
        'dealer hand': i_dealerHand,
        'response': i_response,
    }
    # FIRST CHECK! This function is used for 3 lists, we don't need to know the player's hand in the 'hard' list, so we delete it
    if i_list == hard:
        del basicDict['player hand']
    #     if i_list == splits:
    #         print(splits)
    #         input("THIS IS POSSIBLE because all the lists are EQUAL at the beginning of the code.")
    #     elif i_list == soft:
    #         basicDict['ERROR'] = 'soft' 
    #     elif i_list == hard:
    #         basicDict['ERROR'] = 'hard'
    #     else:
    #         basicDict['ERROR'] = 'neither'
    # else:
    #     pass
    
    # Compare BEFORE appending to the whichever list gets pushed through this function 'dictionary_parser'
    parser_on = True

    while parser_on:
        checking = True
        if i_list == hard:
            while checking:
                if len(hard) >= 100:
                    checking = False
                    break
                elif basicDict in i_list:
                    for i in i_list:
                        if (basicDict['score'] == i['score'] and basicDict['dealer hand'] == i['dealer hand']):
                            checking = False
                else:
                    # print("WE ARE ADDING HARD")
                    if basicDict['score'] > 17 or basicDict['score'] < 8:
                            checking = False
                            break 
                    i_list.append(basicDict)
                    i_list = sorted(i_list, key=lambda d: (d['score'], d['dealer hand']))
                    checking = False
                    # print("HARD LIST SORTED")
            # for dct in i_list:
            #     print(dct)
            print(len(soft))
            print(len(hard))
            print(len(splits))
            # input("HARD PAUSE")
        elif i_list == soft:
            while checking:
                if len(soft) >= 80:
                    checking = False
                    break
                elif basicDict in i_list:
                    for i in i_list:
                        if (basicDict['score'] == i['score'] and basicDict['dealer hand'] == i['dealer hand']):
                            checking = False
                            break
                else:
                    # print("WE ARE ADDING SOFT")
                    if basicDict['score'] > 20:
                            checking = False
                            break 
                    i_list.append(basicDict)
                    i_list = sorted(i_list, key=lambda d: (d['score'], d['dealer hand']))
                    checking = False
                    # print("SOFT LIST SORTED")
            # for dct in i_list:
            #     print(dct)
            print(len(soft))
            print(len(hard))
            print(len(splits))
            # input("SOFT PAUSE")
        elif i_list == splits:
            while checking:
                if len(splits) >= 100:
                    checking = False
                    break
                elif basicDict in i_list:
                    for i in i_list:
                        print(basicDict)
                        print(i)
                        print(f"This is the players score: {basicDict['score']}")
                        print(f"This is the iterable: {i['score']}")
                        print(f"This is the players hand: {basicDict['player hand']}")
                        print(f"This is the iterable: {i['player hand']}")
                        print(f"This is the dealers hand: {basicDict['dealer hand']}")
                        print(f"This is the iterable: {i['dealer hand']}")
                        if (basicDict['score'] == i['score'] and basicDict['player hand'] == i['player hand'] and basicDict['dealer hand'] == i['dealer hand']):
                            checking = False
                            break
                else:
                    # print("WE ARE ADDING SPLITS")
                    i_list.append(basicDict)
                    i_list = sorted(i_list, key=lambda d: (d['score'], d['dealer hand']))
                    checking = False
                    # print("SPLITS LIST SORTED")
            # for dct in i_list:
            #     print(dct)
            print(len(soft))
            print(len(hard))
            print(len(splits))
            # input("SPLIT PAUSE")
        parser_on = False

    # i_list.append(basicDict)
    # # we are making a new list called 'newlist'
    # # which is going to equal a list that gets sorted
    # # that list is 'i_list'
    # #lambda states we are going to choose some parameter as a guide to sort
    # # this i_list is a dictionary 'd'
    # # in this dictionary the parameter we are sorting by is the key 'score' in each dictionary 'd'
    # newlist = sorted(i_list, key=lambda d: (d['score'], d['dealer hand']))
    # i_list = newlist

########################################## CODE BELOW HERE ##########################################

# DEAL CARDS TO DEALER AND PLAYER
for _ in range(2):
    player_hand.append(deal_cards())

for _ in range(1):
    dealer_hand.append(deal_cards())

if 'A' in player_hand:
    if 'A' != player_hand[0]:
        card = player_hand.pop(0)
        # extend made ['10', 'A'] into ['A', '1', '0']
        # player_hand.extend(card)
        player_hand.append(card)

# PLAYER GIVES CHOICE
print(dealer_hand)
print(player_hand)
print(basic_perf(calculate_score(player_hand)))
answer = input("STAND is '1', HIT is '2', DOUBLE DOWN is '3', SPLIT is '4'\n")
# COMPARE PLAYER CHOICE WITH BASIC STRATEGY

if basic_perf(calculate_score(player_hand)) == answer:
    input(f"Good Job!")
    player_tip(basic_perf)
    if 'A' in player_hand:
        print(f"with hand {player_hand}. SOFT {calculate_score(player_hand)}. \n towards dealer's {dealer_hand}.\n")
    else:
        print(f"with hand {player_hand}. HARD {calculate_score(player_hand)}. \n towards dealer's {dealer_hand}.\n")
    player_hand = []
    dealer_hand = []
elif 0 == answer:
    input("The game has stopped.")
else:
    # print(f"Ain't no win! {player_tip(basic_perf)}")
    input(f"Ain't no win!")
    player_tip(basic_perf)
    if 'A' in player_hand:
        print(f"with hand {player_hand}. SOFT {calculate_score(player_hand)}. \n towards dealer's {dealer_hand}.\n")
    else:
        print(f"with hand {player_hand}. HARD {calculate_score(player_hand)}. \n towards dealer's {dealer_hand}.\n")
    player_hand = []
    dealer_hand = []
    # input("Press enter to continue.")
clear()

# PLAY AGAIN OR UNTIL CARDS RUN OUT
