import os
import random
import re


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
# Clubs, Diamonds, Hearts, Spades
suits = ('♣️', '♦️', '♥️', '♠️')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
values = {'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 'Ten': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11}

deck = [] # start empty

for suit in suits:
    for rank in ranks:
        deck.append(rank + suit) #build cards and add to list

number_of_decks = 8
playing_cards = deck * number_of_decks
cut_cards = int(len(playing_cards) // 4)
random.shuffle(playing_cards)
random.shuffle(playing_cards)
random.shuffle(playing_cards)
# we shuffle 3 times
############################################# THE DECK IS MADE ABOVE #############################################

player_cards_1 = []
player_cards_2 = []
dealer_cards = []
discarded_cards = []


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
    #         # player_hand.extend(card)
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
        return int(decks_left)
    elif len(discarded_cards) <= 52:
        return number_of_decks
    else:
        return len(playing_cards)


def HiLo(card_name):
    """You are checking the value of a card."""
    if value(card_name) <= 6:
        count = 1
        return count
    elif value(card_name) >=10:
        count = -1
        return count
    else:
        count = 0
        return count


def RunningCount():
    running_count = []
    for card in discarded_cards:
        running_count.append(HiLo(card))
    return sum(running_count)


def TrueCount():
    """This is the true count that will decide what the play options will be based on"""
    print(f"Running Count: {RunningCount()}")
    print(f"Remaining Decks: {remaining_decks()}")
    true_count = (RunningCount() / remaining_decks())
    return round(true_count, 3)


######################################## COUNT IS MADE ABOVE ########################################



######################################## WRITE CODE BELOW ########################################

# dealersHoleCard = []
# dealersHoleCard.append(dealer_cards[0])

# print(f"{show_hand(dealersHoleCard)} {calculate_score(dealersHoleCard)}")
# print(f"{show_hand(player_cards_1)} {calculate_score(player_cards_1)}")

wins = 0
draws = 0 
losses = 0
# will hit if equal too or less than hit_under
hit_under = 16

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
    
    elif calculate_score(player_cards_1) <= hit_under and len(player_cards_1) <= 4:
        player_cards_1.append(deal_cards())
    # elif calculate_score(player_cards_1) <= hit_under and len(player_cards_1) <= 5:
    #     player_cards_1.append(deal_cards())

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
    
    # input("Press enter to continue.")



