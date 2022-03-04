import os
import random
import re
from BasicStrategyList import hard
from BasicStrategyList import soft
from BasicStrategyList import splits


def clear():
    """screen is cleared when this function is called"""
    os.system('cls || clear')


def value(card):
    """changes card name to a numerical value"""
    if 'Ace' in card:
        return 11
    elif 'Jack'  in card or 'Queen' in card or 'King' in card:
        return 10
    else:
        for i in suits:
            if i in card:
                # deletes all instances of whatever 'i' is from the string
                new_card = card.replace(i, "")
                # uses the new variable as an index for the dictionary defined at the top of program. Its good to recycle.
                return values[new_card]


def show_hand(cards):
    """changes to name to a single char, example: Six♥️ to 6♥️"""
    temp_cards = []
    temp_cards.extend(cards)
    for i in suits:
        for n in range(len(temp_cards)):
            if i in temp_cards[n]:
                if 'Ace' in temp_cards[n]:
                    new_card = temp_cards[n].replace('Ace', "A")
                elif 'King' in temp_cards[n]:
                    new_card = temp_cards[n].replace('King', "K")
                elif 'Queen' in temp_cards[n]:
                    new_card = temp_cards[n].replace('Queen', "Q")
                elif 'Jack' in temp_cards[n]:
                    new_card = temp_cards[n].replace('Jack', "J")
                else:
                    # deletes all instances of whatever 'i' is from the string
                    new_card = temp_cards[n].replace(i, "")
                    new_card = f'{values[new_card]}' + i
                # uses the new variable as an index for the dictionary defined at the top of program. Its good to recycle.
                temp_cards[n] = f'{new_card}'
    return temp_cards


def calculate_score(cards): 
    """ 'cards' means a 'list', dealer and player hands are lists, so they thats where they go. """
    temp_cards = []

    # created temp object for 'cards' so original card lists are not changed or altered.
    temp_cards.extend(cards)

    # turns strings into integers for adding up counts
    for i in range(len(temp_cards)):
        temp_cards[i] = value(temp_cards[i])
    
    #    if 11 in cards and 10 in cards and len(cards) == 2:
    if sum(temp_cards) == 21 and len(temp_cards) == 2:
        return 21
    
    while 11 in temp_cards and sum(temp_cards) > 21:
        if 11 in temp_cards and sum(temp_cards) > 21:
            temp_cards.remove(11)
            temp_cards.append(1)
        else:
            # loop_on = False
            pass
    
    else:
        pass

    return sum(temp_cards)


def check4ace(rank, hand):
    for i in hand:
        if re.search(rank, i):
            return True
    return False


############################################# THE DECK IS MADE BELOW #############################################
class Deck:
    def __init__(self):
        self.suits = suits = ('♣️', '♦️', '♥️', '♠️')
        self.ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
        self.values = {'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 'Ten': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11}
        self.num_of_decks = 1
        pass

    def cards(self):
        bee_cards = [] # start empty
        for suit in self.suits:
            for rank in self.ranks:
                bee_cards.append(rank + suit) #build cards and add to list
        return bee_cards
        pass

    def riffle(self, deck):
        '''
        Shuffle a list like a deck of cards.
        i.e. given a list, split with second set have the extra if len is odd
        and then interleave, second deck's first item after first deck's first item
        and so on. Thus:
        riffle([1,2,3,4,5,6,7])
        returns [1, 4, 2, 5, 3, 6, 7]
        '''
        cut = len(deck) // 2
        # floor division
        deck, second_deck = deck[:cut], deck[cut:]
        for index, item in enumerate(second_deck):
            insert_index = index*2 + 1
            deck.insert(insert_index, item)
        return deck
        # # basic shuffle
        # start with one deck
        # divide into 2 parts
        # splice together
        pass
    
    def strip_cut_shuffle(self, deck):

        old_deck = []
        new_deck = []
        old_deck.extend(deck)
        print(old_deck)
        for i in range(2):
            new_deck.extend(old_deck[slice(0, 12, )])
        return new_deck
        ## NEEDS TO BE FIXED
        # deck into 4 parts
        # top to bottom equals 1 2 3 4
        # switch parts to equal
        # top to bottom equals 4 3 2 1
        pass

    def cut_deck(self, deck):
        # divide deck into 2 parts
        cut = len(deck) // 2
        # floor division
        deck1, second_deck = deck[:cut], deck[cut:]
        # switch top and bottom part
        second_deck.extend(deck1)
        deck = second_deck
        return deck
        pass

    def basic_shuffle(self, deck):
        # riffle
        # riffle
        deck2 = self.riffle(deck)
        print(deck2)
        input("prepause")
        deck2 = self.riffle(deck2)
        print(deck2)
        input("pause")
        # strip cut
        deck2 = self.strip_cut_shuffle(deck2)
        print(deck2)
        input("pause2")
        # riffle
        deck2 = self.riffle(deck2)
        print(deck2)
        input("pause3")
        # cutdeck
        deck2 = self.cut_deck(deck2)
        print(deck2)
        input("pause4")
        return deck2
        pass


    pass

# # Clubs, Diamonds, Hearts, Spades
# suits = ('♣️', '♦️', '♥️', '♠️')
# ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
# values = {'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 'Ten': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11}

deck = Deck()
deck_2 = deck.cards()
deck_2 = deck.strip_cut_shuffle(deck_2)
print(deck_2)
input("Press enter.")
# deck = [] # start empty

# for suit in suits:
#     for rank in ranks:
#         deck.append(rank + suit) #build cards and add to list

number_of_decks = 8
playing_cards = deck * number_of_decks
cut_cards = int(len(playing_cards) // 7)
random.shuffle(playing_cards)
random.shuffle(playing_cards)
random.shuffle(playing_cards)
print(playing_cards)
input()
# we shuffle 3 times
############################################# THE DECK IS MADE ABOVE #############################################

player_cards_1 = []
player_cards_2 = []
dealer_cards = []
discarded_cards = []
# control_deck = []
# control_deck.extend(playing_cards)

def deal_cards():
    """this function is for dealing 1 single card"""
    # BEFORE
    # card = random.choice(deck_in_play).pop()
    # AFTER
    # card = deck_in_play.pop(random.randint(0, len(deck_in_play) - 1))
    if len(playing_cards) <= 5:
        return input("Not enough cards leftover.")
    # FINITE SIZE DECK if used then switch to FINITE WHILE LOOP
    card = playing_cards.pop(len(playing_cards) - 1)

    # INFINITE SIZE DECK if used then switch to INFINITE WHILE LOOP
    # card = random.choice(playing_cards)

    # print(f"THE POPPED CARD IS: {card}")
    discarded_cards.append(card)
    return card


def both_hands():
    """blackjack hands are dealt in the same way as in a real blackjack game"""
    for _ in range(1):
        player_cards_1.append(deal_cards())

    for _ in range(1):
        dealer_cards.append(deal_cards())

    for _ in range(1):
        player_cards_1.append(deal_cards())

    for _ in range(1):
        dealer_cards.append(deal_cards())

    # if re.search('Ace', player_cards_1[1]):
    #     if re.search('Ace', player_cards_1[0]) == None:
    #         card = player_cards_1.pop(0)
    #         # extend made ['10', 'A'] into ['A', '1', '0']
    #         # player_cards_1.extend(card)
    #         player_cards_1.append(card)
    
    if check4ace('Ace', player_cards_1):
        if 'Ace' not in player_cards_1[0]:
            card = player_cards_1.pop(0)
            player_cards_1.append(card)


def clear_hands():
    global player_cards_1
    global dealer_cards
    player_cards_1 = []
    dealer_cards = []


######################################## COUNT IS MADE BELOW ########################################


def remaining_decks():
    if len(discarded_cards) >= 52:
        decks_used = len(discarded_cards) / 52
        decks_left = number_of_decks - decks_used
        if decks_left <= 1:
            return 1
        else:
            return int(decks_left)
    elif len(discarded_cards) <= 52:
        return number_of_decks
    else:
        return len(playing_cards)

def RAPC(card_name):
    """You are checking the value of a card."""
    if value(card_name) == 3 or value(card_name) == 4 or value(card_name) == 6:
        count = 3
        return count
    elif value(card_name) == 2 or value(card_name) == 7:
        count = 2
        return count
    elif value(card_name) == 5:
        count = 4
        return count
    elif value(card_name) == 9:
        count = -1
        return count
    elif value(card_name) == 10:
        count = -3
        return count
    elif value(card_name) == 11:
        count = -4
        return count
    else:
        count = 0
        return count

def RunningCount():
    running_count = []
    for card in discarded_cards:
        running_count.append(RAPC(card))
    return round(sum(running_count), 2)

def TrueCount():
    """This is the true count that will decide what the play options will be based on"""
    print(f"RAPC Count: {RunningCount()}")
    print(f"True Count: {round(RunningCount()/remaining_decks(), 2)}")
    print(f"Remaining Decks: {remaining_decks()}")
    print(f"Number of cards left: {len(playing_cards)}")
    if remaining_decks() == 0:
        return "DECK EMPTY"
    # true_count = (RunningCountHiLo() / remaining_decks())
    # return round(true_count, 3)


######################################## COUNT IS MADE ABOVE ########################################

######################################## STRATEGY IS MADE BELOW ########################################


def Illustrious18(score=calculate_score(player_cards_1)): # 'score' is where the score of your hand goes
    true_count = TrueCount()
    check_on = True
    # check_on returns index of 2 if statement is True and there is a match, which is no good, otherwise, no return 
    while check_on:
        if score == 14 and value(dealer_cards[0]) == 10:
            index = 3
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and value(dealer_cards[0]) == 10 and true_count < 4:
            index = 0
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and value(dealer_cards[0]) == 9:
            index = 2
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and value(dealer_cards[0]) == 'A':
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
        if score == 16 and value(dealer_cards[0]) == 10:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 15 and value(dealer_cards[0]) == 10:
            index = 4
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 20 and value(player_cards_1[0]) == 10 and value(player_cards_1[1]) == 10 and value(dealer_cards[0]) == 5:
            index = 5
            if true_count >= index:
                return 4
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 20 and value(player_cards_1[0]) == 10 and value(player_cards_1[1]) == 10 and value(dealer_cards[0]) == 6:
            index = 4
            if true_count >= index:
                print("Return 1")
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 10 and value(dealer_cards[0]) == 10:
            index = 4
            if true_count >= index:
                return 4
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 12 and value(dealer_cards[0]) == 3:
            index = 2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 12 and value(dealer_cards[0]) == 2:
            index = 3
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 11 and value(dealer_cards[0]) == 'A':
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 9 and value(dealer_cards[0]) == 2:
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 10 and value(dealer_cards[0]) == 'A':
            index = 4
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 9 and value(dealer_cards[0]) == 7:
            index = 3
            if true_count >= index:
                return 3
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 16 and value(dealer_cards[0]) == 9:
            index = 5
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 13 and value(dealer_cards[0]) == 2:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 12 and value(dealer_cards[0]) == 4:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 12 and value(dealer_cards[0]) == 5:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 12 and value(dealer_cards[0]) == 6:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        elif score == 13 and value(dealer_cards[0]) == 3:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return perfect_basic(hand=player_cards_1, score=score)
                break
        else:
            index_on = False
            return perfect_basic(hand=player_cards_1, score=score)

def basic_hard(score):
    index_on = True
    # index_on returns index of 1 if there is a match else index of 0 if no match found
    # print("REACHED BASIC")
    while index_on:
        if score <= 8:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
            elif (2 <= value(dealer_cards[0]) <= 10):
                return 2
            else:
                return 2
        elif score == 9:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
            elif (3 <= value(dealer_cards[0]) <= 6):
                return 3
            else:
                return 2
        elif score == 10:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
            elif (2 <= value(dealer_cards[0]) <= 9):
                return 3
            else:
                return 2
        elif score == 11:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 3
            elif (2 <= value(dealer_cards[0]) <= 10):
                return 3
            else:
                return 3
        elif score == 12:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
            elif (4 <= value(dealer_cards[0]) <= 6):
                return 1
            else:
                return 2
        elif score == 13:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
            elif (2 <= value(dealer_cards[0]) <= 6):
                return 1
            else:
                return 2
        elif score == 14:
            # print("REACHED 14")
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
                else:
                    pass
            elif (2 <= value(dealer_cards[0]) <= 6):
                return 1
            else:
                # print("REACHED 7")
                return 2
        elif score == 15:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
            elif (2 <= value(dealer_cards[0]) <= 6):
                return 1
            else:
                return 2
        elif score == 16:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    return 2
            elif (2 <= value(dealer_cards[0]) <= 6):
                return 1
            else:
                return 2
        elif score >= 17:
            if value(dealer_cards[0]) == 11:
                if dealer_cards[0] == 'A':
                    # WE CAN REACH HERE WHEN PLAYER HAS SCORE 20 and DEALER HAS Ace
                    return 1
            elif (2 <= value(dealer_cards[0]) <= 10):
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
        if 'A' in player_cards_1 and (len(player_cards_1) == 2):
            if score == 13:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return 2
                elif (5 <= value(dealer_cards[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 14:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return 2
                elif (5 <= value(dealer_cards[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 15:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return 2
                elif (4 <= value(dealer_cards[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 16:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return 2
                elif (4 <= value(dealer_cards[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 17:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return 2
                elif (3 <= value(dealer_cards[0]) <= 6):
                    return 3
                else:
                    return 2
            elif score == 18:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return 2
                elif (2 <= value(dealer_cards[0]) <= 6):
                    return 3
                elif (7 <= value(dealer_cards[0]) <= 8):
                    return 1
                else:
                    return 2
            elif score == 19:
                # print("REACHED 14")
                if value(dealer_cards[0]) == 11:
                    print("INSIDE")
                    if dealer_cards[0] == 'A':
                        return 1
                elif (2 <= value(dealer_cards[0]) <= 5):
                    return 1
                elif (value(dealer_cards[0]) == 6):
                    return 3                    
                else:
                    return 1
            elif score == 20:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return 1
                elif (2 <= value(dealer_cards[0]) <= 10):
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
        if (len(player_cards_1) == 2):
            if score == 4:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return basic_hard(score)
                elif 2 <= value(dealer_cards[0]) <= 3:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                elif 2 <= value(dealer_cards[0]) <= 3:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 6:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return basic_hard(score)
                elif 2 <= value(dealer_cards[0]) <= 3:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                elif 2 <= value(dealer_cards[0]) <= 3:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 8:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return basic_hard(score)
                elif 5 <= value(dealer_cards[0]) <= 6:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                else:
                    return basic_hard(score)
            elif score == 10:
                return basic_hard(score)
            elif score == 12:
                if value(player_cards_1[0]) == 11:
                    return 4
                elif value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return basic_hard(score)
                elif value(dealer_cards[0]) == 2:
                    print("If DoubleAfterSplit offed then: ")
                    return 4
                elif 3 <= value(dealer_cards[0]) <= 6:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 14:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return basic_hard(score)
                elif 2 <= value(dealer_cards[0]) <= 7:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 16:
                return 4
            elif score == 18:
                if value(dealer_cards[0]) == 11:
                    if dealer_cards[0] == 'A':
                        return basic_hard(score)
                elif 2 <= value(dealer_cards[0]) <= 6:
                    return 4
                elif 8 <= value(dealer_cards[0]) <= 9:
                    return 4
                else:
                    return basic_hard(score)
            elif score == 20:
                return basic_hard(score)
        else:
            return basic_hard(score)

def basic_perf(score):
    if len(player_cards_1) >= 2:
        if player_cards_1[0] == player_cards_1[1]:
            return basic_splits(score)
        elif 'A' in player_cards_1:
            return basic_soft(score)
        else:
            return basic_hard(score)

def Illustrious18(score): # 'score' is where the score of your hand goes
    true_count = TrueCount()
    check_on = True
    # check_on returns index of 2 if statement is True and there is a match, which is no good, otherwise, no return 
    while check_on:
        if score == 14 and value(dealer_cards[0]) == 10:
            index = 3
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and value(dealer_cards[0]) == 10 and true_count < 4:
            index = 0
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and value(dealer_cards[0]) == 9:
            index = 2
            if true_count >= index:
                return 0
            else:
                check_on = False
                break
        elif score == 15 and value(dealer_cards[0]) == 'A':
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
        if score == 16 and value(dealer_cards[0]) == 10:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 15 and value(dealer_cards[0]) == 10:
            index = 4
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 20 and value(player_cards_1[0]) == 10 and value(player_cards_1[1]) == 10 and value(dealer_cards[0]) == 5:
            index = 5
            if true_count >= index:
                return 4
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 20 and value(player_cards_1[0]) == 10 and value(player_cards_1[1]) == 10 and value(dealer_cards[0]) == 6:
            index = 4
            if true_count >= index:
                print("Return 1")
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 10 and value(dealer_cards[0]) == 10:
            index = 4
            if true_count >= index:
                return 4
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and value(dealer_cards[0]) == 3:
            index = 2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and value(dealer_cards[0]) == 2:
            index = 3
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 11 and value(dealer_cards[0]) == 'A':
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 9 and value(dealer_cards[0]) == 2:
            index = 1
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 10 and value(dealer_cards[0]) == 'A':
            index = 4
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 9 and value(dealer_cards[0]) == 7:
            index = 3
            if true_count >= index:
                return 3
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 16 and value(dealer_cards[0]) == 9:
            index = 5
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 13 and value(dealer_cards[0]) == 2:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and value(dealer_cards[0]) == 4:
            index = 0
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and value(dealer_cards[0]) == 5:
            index = -2
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 12 and value(dealer_cards[0]) == 6:
            index = -1
            if true_count >= index:
                return 1
            else:
                index_on = False
                return basic_perf(score)
                break
        elif score == 13 and value(dealer_cards[0]) == 3:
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
    if len(player_cards_1) == 0:
        print("NO TIPS")
    # TIPS are HIT, STAND, DOUBLE DOWN, SPLIT
    elif strategy(score=calculate_score(player_cards_1)) == 0:
        # REGULAR STRATEGY
        print("Bad Hand. HIT it out. ")
    elif strategy(score=calculate_score(player_cards_1)) == 1:
        # STAND
        print("STAND.")
    elif strategy(score=calculate_score(player_cards_1)) == 2:
        # HIT
        print("HIT.")
    elif strategy(score=calculate_score(player_cards_1)) == 3:
        # DOUBLE DOWN
        print("DOUBLE DOWN.")
    elif strategy(score=calculate_score(player_cards_1)) == 4:
        # SPLIT
        print("SPLIT.")
    elif strategy(score=calculate_score(player_cards_1)) == None:
        # REGULAR STRATEGY
        print("Program returned 'None' check code the code for ERRORs.")
    print(f"The DEALER's HaNd is {dealer_cards}")

def perfect_basic(hand, score):
    if len(hand) == 2:
        if hand[0] == hand[1]:
            for i in splits:
                if i['player hand'] == hand:
                    print(f"The choice for double {player_cards_1[0]} is to {i['response']}")
                    return i['response']
        elif 'A' in hand:
            for i in soft:
                if i['player hand'] == hand:
                    print(f"The choice for a SOFT {score} is to {i['response']}")
                    return i['response']            
        else:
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
    


######################################## STRATEGY IS MADE ABOVE ########################################

######################################## WRITE CODE BELOW ########################################

# dealersHoleCard = []
# dealersHoleCard.append(dealer_cards[0])

# print(f"{show_hand(dealersHoleCard)} {calculate_score(dealersHoleCard)}")
# print(f"{show_hand(player_cards_1)} {calculate_score(player_cards_1)}")

wins = 0
draws = 0 
losses = 0
# will hit if equal too or less than hit_under
hit_under = 14

dealer_deals = True

while dealer_deals:

    clear()
    # if len(playing_cards) <= cut_cards:
    #         dealer_deals = False
    #         break
    print(f"Wins: {wins}")
    print(f"Draws: {draws}")
    print(f"Losses: {losses}")
    if losses > 0:
        print(f"{round(wins/(losses+wins), 5)} chance of winning.")
    print(f"True Count: {TrueCount()}")
    print(f"{wins+draws+losses} total plays")
    print(f"Dealer hand is {show_hand(dealer_cards)} {calculate_score(dealer_cards)}")
    print(f"Your hand is {show_hand(player_cards_1)} {calculate_score(player_cards_1)}")
    if player_cards_1 == [] and dealer_cards == []:
        both_hands()
        continue

    if len(dealer_cards) == 2 and calculate_score(dealer_cards) == 21:
        if len(player_cards_1) == 2 and calculate_score(player_cards_1) == 21:
            print("PUSH")
            draws += 1
            clear_hands()
            if playing_cards == [] or len(playing_cards) <= cut_cards:
                dealer_deals = False
                break
            both_hands()
        else:
            print("You Lose.")
            losses += 1
            clear_hands()
            if playing_cards == [] or len(playing_cards) <= cut_cards:
                dealer_deals = False
                break
            both_hands()
    elif len(player_cards_1) == 2 and calculate_score(player_cards_1) == 21:
        print("YOU WIN!")
        wins += 1
        clear_hands()
        if playing_cards == [] or len(playing_cards) <= cut_cards:
            dealer_deals = False
            break
        both_hands()
    
    # elif calculate_score(player_cards_1) <= hit_under and len(player_cards_1) == 2 and RunningCount() >= 3:
    #     player_cards_1.append(deal_cards())
    elif calculate_score(player_cards_1) <= hit_under and len(player_cards_1) <= 2:
        player_cards_1.append(deal_cards())

    elif calculate_score(player_cards_1) > 21:
        print("You BUST!")
        losses += 1
        clear_hands()
        if playing_cards == [] or len(playing_cards) <= cut_cards:
            dealer_deals = False
            break
        both_hands()
    
    elif calculate_score(dealer_cards) < 17:
        dealer_cards.append(deal_cards())
    elif calculate_score(dealer_cards) > 21:
        print("Dealer BUSTS")
        print("You Win!")
        wins += 1
        clear_hands()
        if playing_cards == [] or len(playing_cards) <= cut_cards:
            dealer_deals = False
            break
        both_hands()
    elif calculate_score(dealer_cards) > calculate_score(player_cards_1):
        print("You Lose.")
        losses += 1
        clear_hands()
        if playing_cards == [] or len(playing_cards) <= cut_cards:
            dealer_deals = False
            break
        both_hands()
    elif calculate_score(dealer_cards) == calculate_score(player_cards_1):
        print("PUSH")
        draws += 1
        clear_hands()
        if playing_cards == [] or len(playing_cards) <= cut_cards:
            dealer_deals = False
            break
        both_hands()
    else:
        print("YOU WIN!")
        wins += 1
        clear_hands()
        if playing_cards == [] or len(playing_cards) <= cut_cards:
            dealer_deals = False
            break
        both_hands()
    
    input("Press enter to continue.")


"""GOOD PLAY - after 5plays 3+ after 10plays 3+ (''CHECKED'')
OKAY PLAY - after 5plays 3+ after 10plays lower 3+ (CHECKED)
OKAY - after 5plays 3+ after 10plays lower ++ 
GOOD after 4 decks - after 5plays 3+ after 10plays -3 

GOOD after 3 decks- after 5plays ++ after 10plays lower -- (checked)
NO GOOD - after 5plays ++ after 10plays lower ++ 
GOOD PLAY - after 5plays ++ after 10plays ++ 
GOOD PLAY - after 5plays ++ after 10plays 3+ (''CHECKED'')

GOOD PLAY - after 5plays 0 after 10plays 3+ (CHECKED) SLUGGER-
NO GOOD - after 5plays 0 after 10plays ++
NO GOOD - after 5plays 0 after 10plays 3- (checked) maybe

NO GOOD - after 5plays -- after 10plays 3- (CHECKED)
NO GOOD - after 5plays -- after 10plays -- (checked)
NO GOOD - after 5plays -- after 10plays ++
OKAY - after 5plays -- after 10plays 0 (CHECKED)
OKAY - after 5plays -- after 10plays 3+

NO GOOD - after 5plays 3- after 10plays 3- (CHECKED)
GOOD after 4 decks - after 5plays 3- after 10plays lower 3-
NO GOOD - after 5plays 3- after 10plays 0
NO GOOD - after 5plays 3- after 10plays -- (CHECKED) SLUGGER+
NO GOOD - after 5plays 3- after 10plays ++"""
