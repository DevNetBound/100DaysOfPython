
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

from random import choice
import os
from art import logo

def clear():
    os.system("cls || clear")

# deal cards out

def deal_card():
    """Returns random card from deck."""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = choice(cards)
    return card

def calculate_score(cards):
    #    if 11 in cards and 10 in cards and len(cards) == 2:
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(player_score, dealer_score):
    if player_score == dealer_score:
        return "PUSH"
    elif dealer_score == 0:
        return "Your lost, dealer has blackjack"
    elif player_score == 0:
        return "You have a BLACKJACK!"
    elif player_score > 21:
        return "You went over. You lose."
    elif dealer_score > 21:
        return "Dealer BUSTs. You win!"
    elif player_score > dealer_score:
        return "You won!"
    else:
        return "You lose."

clear()

def play_game():

    print(logo)

    player_cards = []
    dealer_cards = []
    is_game_over = False

    for _ in range(2):
        player_cards.append(deal_card())
        dealer_cards.append(deal_card())

    while not is_game_over:

        player_score = calculate_score(player_cards)
        dealer_score = calculate_score(dealer_cards)
        print(f"    You cards: {player_cards}, current score: {player_score}")
        print(f"    You cards: Dealer's first card: {dealer_cards[0]}")


        if player_score == 0 or dealer_score == 0 or player_score > 21:
            is_game_over = True
        else:
            player_continues = input("Type 'y' to hit, type 'n' to stand: ").lower()
            if player_continues == 'y':
                player_cards.append(deal_card())
            else:
                is_game_over = True


    while dealer_score != 0 and dealer_score < 17:
        dealer_cards.append(deal_card())
        dealer_score = calculate_score(dealer_cards)


    print(f"    Your hand is: {player_cards}, current score: {player_score}")
    print(f"    Dealer's final hand is: {dealer_cards}, final score is: {dealer_score}")
    print(compare(player_score, dealer_score))

while input("Do you want to play BlackJack? ").lower() == 'y':
    clear()
    play_game()


