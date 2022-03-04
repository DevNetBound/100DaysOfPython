# Split string method
names_string = input("Give me everybody's names, separated by a comma. ")
names = names_string.split(", ")
# 🚨 Don't change the code above 👆

#Write your code below this line 👇

# I made sure to review the kast exercise video and .py file.

import random

# print(names)
# print(len(names))
# random_name = random.randint(0, len(names))
# print(names[random_name])

random_name = random.randint(0, len(names) - 1)
lucky1 = names[random_name]

print(f"{lucky1} is going to buy the meals today!")
# I got it right above!

# solution below

#Get total number of items in list
# num_items = len(names)

# minus 1 because lists begin with the number 0.
# so a list of 50 will have its item list from item 0 to item 49
# mistake was made above because minus 1 was not subtracted

# random_choice = random.randint(0, num_items - 1)
# person_who_will_pay = names[random_choice]
# print(person_who_will_pay + " is going to buy the meal today.")

# person_who_will_pay = random.choice(names)
# print(person_who_will_pay + " is going to buy the meal today.")

