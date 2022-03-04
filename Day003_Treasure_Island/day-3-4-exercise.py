# 🚨 Don't change the code below 👇
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M, or L ")
add_pepperoni = input("Do you want pepperoni? Y or N ")
extra_cheese = input("Do you want extra cheese? Y or N ")
# 🚨 Don't change the code above 👆

#Write your code below this line 👇

if size == "S":
  bill = 15
  print("Small pizzas are $15.")
elif size =="M":
  bill = 20
  print("Medium pizzas are $20.")
elif size =="L":
  bill = 25
  print("Large pizzas are $25.")
else:
  print("You did not choose a pizza size, please try again.")

if add_pepperoni == "Y":
  bill += 2
  print("You added pepperoni for $2.")
else:
  print("No pepperoni added.")

if extra_cheese == "Y":
  bill += 3
  print("You added extra cheese for $3.")
else:
  print("No extra cheese added.")

print(f"Your final bill is ${bill}.")

# I forgot to define bill as 0 at the beginning of my code.
# I misread the instructions.
# It was suppose to be 2 dollars for pepperoni on small pizza and 3 dollars for pepperoni on medium or large.
# Also, extra cheese was 1 dollar, not 3 dollars.

# Solution below

# bill = 0
#
# if size == "S":
#     bill += 15
# elif size == "M":
#     bill +=20
# else:
#     bill += 25
#
# if add_pepperoni == "Y":
#     if size == "S":
#         bill += 2
#     else:
#         bill =+ 3
#
# if extra_cheese == "Y":
#     bill += 1
#
# print(f"Your final bill is ${bill}.")