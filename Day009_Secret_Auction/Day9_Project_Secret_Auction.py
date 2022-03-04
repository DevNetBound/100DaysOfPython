from os import system
from art import logo

def clear():
    system("cls || clear")

print(logo)

#HINT: You can call clear() to clear the output in the console.

bids = {}
bidding_finished = False

def find_highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
    if bid_amount > highest_bid: 
        highest_bid = bid_amount
        winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")

# This while loop adds the bidders and the function above cycles through 
# and finds the highest bidder with a for loop

while not bidding_finished:

    name = input("What is your name?: ")
    price = int(input("What is your bid?: $"))
    bids[name] = price
    should_continue = input("Are there any other bidders? Type 'yes or 'no'.\n").lower()
    if should_continue == "no":
        clear()
        bidding_finished = True
        find_highest_bidder(bids)
    elif should_continue == "yes":
        clear()
  

# My corrected code begins here

# bids = []
# winner = {}

# def Auction_Book():
#     # By using global, I can access the winner variable outside of the function
#     # Variables in functions stay within functions
#     # Variables outside of functions do not apply within functions
#     # So you can essentially only use variables defined within a function, within that function
#     # the 'global' switch wasn't part of the early lessons, so I won't count it.
#     # It works though
#     global winner
#     new_bids = {}
#     high_bid = {'name': 'The House', 'bid': 0}
#     bid_is_ongoing = True

#     while bid_is_ongoing:
#         # print(new_bids)
#         bidder_name = input("What's your name? ")
#         bidder_price = int(input("How much are you bidding? $"))

#         new_bids['name'] = bidder_name
#         new_bids['bid'] = bidder_price

#         bids.append(new_bids)

#         # print(new_bids)
#         # print(high_bid)

#         if int(new_bids['bid']) > int(high_bid['bid']):
#             high_bid = new_bids
#             print('We have a NEW HIGHEST BIDDER!')
#         else:
#             print('Your bid was not high enough.')
#             pass

#         bid_again = input("Is there another bidder? ").lower()
#         if bid_again == ('n'):
#             clear()
#             new_bids = {}
#             bid_is_ongoing = False
#         else:
#             clear()
#             new_bids = {}
#             continue

#     winner = high_bid

#     print(f"The new bids are {new_bids}.")
#     print(f"The highest bid was {high_bid['name']} with a bid of ${high_bid['bid']}!")


# Auction_Book()

# for dict in bids:
#     print(f"The bidder {dict['name']} has a bid of {dict['bid']}.")

# print(f"The winner is {winner['name']}!")

# My corrected code ends here






# My code begins here

# bids = []
# winner = {}

# def Auction_Book():
#     new_bids = {}
#     high_bid = {'name': 'The House', 'bid': 0}
#     bid_is_ongoing = True
#     while bid_is_ongoing:
#         # print(new_bids)
#         bidder_name = input("What's your name? ")
#         bidder_price = int(input("How much are you bidding? $"))

#         new_bids['name'] = bidder_name
#         new_bids['bid'] = bidder_price

#         bids.append(new_bids)

#         # print(new_bids)
#         # print(high_bid)

#         if int(new_bids['bid']) > int(high_bid['bid']):
#             high_bid = new_bids
#             print('We have a NEW HIGHEST BIDDER!')
#         else:
#             print('Your bid was not high enough.')
#             pass

#         bid_again = input("Is there another bidder? ").lower()
#         if bid_again == ('y'):
#             clear()
#             new_bids = {}
#             continue
#         else:
#             clear()
#             new_bids = {}
#             bid_is_ongoing = False

#     print(f"The new bids are {new_bids}.")
#     print(f"The highest bid was {high_bid['name']} with a bid of ${high_bid['bid']}!")
#     winner = high_bid
#     print(f"The winner is {winner['name']}")
    
            
# Auction_Book()

# print(bids)
# print(winner)
# print(f"The winner is {winner['name']}")

# My code ends here


















# def cleari():
#     system("cls || clear")
# clear = cleari()

# cleari() <-- is a function call
# clear = cleari() <-- assigning the return value from the fucntion call.  In this case, None.
# clear = cleari  <--- assigning the same identifier as cleari
# clear() <-- since its the same identifier as cleari, it now calls the same function cleari()

# print("Hi")
# print("Hi")

# print(f"{cleari()}")
# and in this instance, the function is called. which clears the terminal, then the value is provided and printed.

# print(f"{clear}")
# only provides the return value 'None' and doesn't provide a function call, so all the 'Hi's will be seen


# clear()
