############### Blackjack Project #####################

############### Our Blackjack House Rules #####################

## The deck is unlimited in size. 
## There are no jokers. 
## The Jack/Queen/King all count as 10.
## The the Ace can count as 11 or 1.
## Use the following list as the deck of cards:
## cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
## The cards in the list have equal probability of being drawn.
## Cards are not removed from the deck as they are drawn.
## The computer is the dealer.

##################### Code Below This Line #####################
############### Blackjack Project #####################

############### Our Blackjack House Rules #####################

## The deck is unlimited in size. 
## There are no jokers. 
## The Jack/Queen/King all count as 10.
## The the Ace can count as 11 or 1.
## Use the following list as the deck of cards:
## cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
## The cards in the list have equal probability of being drawn.
## Cards are not removed from the deck as they are drawn.
## The computer is the dealer.

##################### Code Below This Line #####################

import random
import os


cards = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']

dealer_cards = []

player_cards = []

def clear():
    os.system("cls || clear")

def starting_hands():
    for number in range(0, 2):
        dealer_cards.append(random.choice(cards))
        player_cards.append(random.choice(cards))
    pass

def hand_total(hand):
    total = 0
    for item in hand:
        if item == 'K' or item == 'Q' or item == 'J':
            total += 10
        elif item == 'A':
            if (total + 11) > 21:
                total += 1
            else:
                total += 11
        else:
            total += int(item)
        continue
    return total

def blackjack():
    game_on = True
    starting_hands()
    while game_on:
        dealer_total = hand_total(dealer_cards)
        player_total = hand_total(player_cards)
        print(f"The dealer has: \n{dealer_cards}")
        print(f"Dealer points are: \n{dealer_total}")
        print(f"You have: \n{player_cards}")
        print(f"Your points are: \n{player_total}")
        if dealer_total == 21:
            print(f"Dealer has BLACKJACK!")
        if player_total == 21:
            print(f"Player has BLACKJACK!")
        if dealer_total == 21 and player_total == 21:
            return blackjack()
        decision = input("Would you like to 'hit' or 'stand'?").lower()
        if decision == 'hit':
            new_card = random.choice(cards)
            print(f"You received a {new_card}")
            player_cards.append(new_card)
            player_total = hand_total(player_cards)
            print(f"Your points are: \n{player_total}")
        elif decision == 'stand':
            if dealer_total > player_total:
                while dealer_total < 17:
                    dealer_cards.append(random.choice(cards))
                    dealer_total = hand_total(dealer_cards)
            elif dealer_total == player_total:
                return blackjack()
            else:
                print(f"You win with {player_total} while dealer had {dealer_total}")
        else:
            play_again = input("Do you want to play again?").lower()
            if play_again == 'yes':
                blackjack()
            else:
                game_on = False
                print("Thanks for playing!")
                break




blackjack()


