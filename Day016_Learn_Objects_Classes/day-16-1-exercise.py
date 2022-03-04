
# from turtle import Turtle, Screen
# # object = Class()
# timmy = Turtle()

# print(timmy)
# # 'object'.'method'
# # timmy.'method'
# timmy.shape('turtle')
# timmy.color('purple')
# timmy.forward(250)
# timmy.right(90)
# timmy.forward(250)
# timmy.left(90)
# timmy.forward(250)
# timmy.left(90)
# timmy.forward(250)
# timmy.left(90)
# timmy.forward(250)
# timmy.left(90)

# my_screen = Screen()
# print(my_screen.canvheight)
# my_screen.exitonclick()

from prettytable import PrettyTable

# table = PrettyTable()
# table.add_column("Suits", ["Clubs", "Diamonds", "Hearts", "Spades"])
# table.add_column("# of Aces", ["4", "4", "4", "4"])
# table.align = 'l'
# print(table)


############################################# THE DECK IS MADE BELOW #############################################
suit_ref = ('clubs', 'diamonds', 'hearts', 'spades')
suits = ('♣️', '♦️', '♥️', '♠️')
ranks = ('Two', 'Three', 'Four', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
values = {'Two': 2, 'Three': 3, 'Four': 4, 'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 'Ten': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11}

deck = [] # start empty

for suit in suits:
    for rank in ranks:
        deck.append(rank + suit) #build cards and add to list

############################################# THE DECK IS MADE ABOVE #############################################
import re
from os import system

def clear():
    system('cls || clear')

def check4ace(rank, list):
    for i in list:
        if re.search(rank, i):
            return True
    return False

def decks(suit):
    suit_deck = []
    for rank in ranks:
        suit_deck.append(rank + suit)
    # the 'if' statement relocates all non-Ace's to the end of 
    # the list called 'suit_deck', until an 'Ace' reaches the front of list
    if check4ace('Ace', suit_deck):
        # if 'Ace' not in suit_deck[0]:
        while 'Ace' not in suit_deck[0]:
            card = suit_deck.pop(0)
            suit_deck.append(card)
    return suit_deck

table_of_suits = PrettyTable()

# had to relocate the index variable out of the 'for' loop, otherwise 
# after '+= 1' was added to the index, it would reset back to 
# zero at the beginning of the 'for' loop 
index = 0
for suit in suits:
    # index = 0
    table_of_suits.add_column(suit_ref[index]+suit, decks(suit))
    index += 1
clear()

print(table_of_suits)