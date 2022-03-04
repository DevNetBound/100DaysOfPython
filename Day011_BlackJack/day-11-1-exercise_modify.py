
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


def clear():
    os.system("cls || clear")

cards = ['11', '2', '3', '4', '5', '6', '7', '8', '9', '10', '10', '10', '10']

dealer_cards = []
player_cards = []

def dealer_hand():
    for number in range(0, 2):
        dealer_cards.append(random.choice(cards))
    pass

def player_hand():
    for number in range(0 ,2):
        player_cards.append(random.choice(cards))
    number = number

def hand_total(hand):
    total = 0
    for item in hand:
        total += int(item)
        continue
    return total

def show_score(player, dealer):
    player_score = hand_total(player)
    print(f"Your cards: {player_cards}, current score: {player_score} \nDealer's first card: {dealer_cards[0]}")
    pass

def show_final_score(player, dealer):
    player_score = hand_total(player)
    dealer_score = hand_total(dealer)
    print(f"Your cards: {player_cards}, current score: {player_score}")
    print(f"Dealer's cards: {dealer_cards}, dealer score: {dealer_score}")
    pass

def play_game():
    decision = input("Do you want to play BLACKJACK?? Type 'y' or 'n': ").lower()
    if decision == 'n':
        return False
    elif decision == 'y':
        dealer_cards = []
        player_cards = []
        return True
    else:
        return None

def score_check(player, dealer):
    dealerp = hand_total(dealer)
    playerp = hand_total(player)
    if dealerp < 17:
        if playerp > 21:
            print("You Lost!!")
            return "GAME OVER!"
        while dealerp <= 16:
            dealer_cards.append(random.choice(cards))
            dealerp = hand_total(dealer)
            if dealerp > 21:
                print("You win! Dealer BUSTS!")
                show_final_score(player_cards, dealer_cards)
                break
            elif playerp < dealerp <= 21:
                print("Dealer wins!")
                play_game()
    elif dealerp > 16:
        if dealerp == 21:
            print("Dealer has BLACKJACK!\n You Lose!")
            show_final_score(player_cards, dealer_cards)
        elif playerp == dealerp:
            print("Its a draw!")
        else:
            print("You BUST?")
            show_final_score(player_cards, dealer_cards)
            return play_game()
    else:
        return '404'

def blackjack():
    game_on = True
    clear()
    game_on = play_game()
    dealer_hand()
    player_hand()
    if hand_total(player_cards) == 21:
        print("You have BLACKJACK! \nYou Win!")
        show_final_score(player_cards, dealer_cards)
        return 
    while game_on:
        clear()
        if hand_total(player_cards) == 21:
            score_check(player_cards, dealer_cards)
            show_final_score(player_cards, dealer_cards)
            return 
        show_score(player_cards, dealer_cards)

        if hand_total(player_cards) > 21:
            print("You have BUST! \nYou LOST!")
            show_final_score(player_cards, dealer_cards)
            game_on = False
            break

        decision = input("Type 'y' to get another card, type 'n' to pass: ")
        if decision == 'y':
            player_cards.append(random.choice(cards))
            show_score(player_cards, dealer_cards)
            if hand_total(player_cards) > 21:
                score_check(player_cards, dealer_cards)
            else:
                continue
        elif decision == 'n':
            score_check(player_cards, dealer_cards)
            show_final_score(player_cards, dealer_cards)
            game_on = False
            break

blackjack()

