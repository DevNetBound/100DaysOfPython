# print("Angela".lower())
# print("Angela".count("a"))
# lower_case_name = "Angela".lower()
# print(lower_case_name.count("a"))

# 🚨 Don't change the code below 👇
print("Welcome to the Love Calculator!")
name1 = input("What is your name? \n")
name2 = input("What is their name? \n")
# 🚨 Don't change the code above 👆

# Write your code below this line 👇


name1l = name1.lower()
name2l = name2.lower()

count1 = 0
count2 = 0

count1 += int(name1l.count("t"))
count1 += int(name1l.count("r"))
count1 += int(name1l.count("u"))
count1 += int(name1l.count("e"))

count2 += int(name1l.count("l"))
count2 += int(name1l.count("o"))
count2 += int(name1l.count("v"))
count2 += int(name1l.count("e"))

count1 += int(name2l.count("t"))
count1 += int(name2l.count("r"))
count1 += int(name2l.count("u"))
count1 += int(name2l.count("e"))

count2 += int(name2l.count("l"))
count2 += int(name2l.count("o"))
count2 += int(name2l.count("v"))
count2 += int(name2l.count("e"))

love_score = f'{count1}'+f'{count2}'
love_score = int(love_score)
print(love_score)

if love_score < 10 or love_score > 90:
    print(f"Your score is {love_score}, you go together like coke and mentos.")
# instead of love_score >= 40 and love_score <= 50 use simpler and shorter way below.
# This snippet is the same as the previous comment. 40 <= love_score <= 50
elif 40 <= love_score <= 50:
    print(f"Your score is {love_score}, you are alright together.")
else:
    print(f"Your score is {love_score}.")

# Correct is below

# combined_string = name1 + name2
# lower_case_string = combined_string.lower()
# #What is weird is that the 'lower' above was missing "()" but error indicated line 57...
# t = lower_case_string.count("t")
# r = lower_case_string.count("r")
# u = lower_case_string.count("u")
# e = lower_case_string.count("e")
#
# true = t + r + u + e
#
# l = lower_case_string.count("l")
# o = lower_case_string.count("o")
# v = lower_case_string.count("v")
# e = lower_case_string.count("e")
#
# love = l + o + v + e
#
# love_score = int(str(true) + str(love))
#
# # int_score = int(love_score)
#
# if (love_score < 10) or (love_score > 90):
#   print(f"Your score is {love_score}, you go together like coke and mentos.")
# elif (love_score >= 40) and (love_score <= 50):
#   print(f"Your score is {love_score}, you are alright together.")
# else:
#   print(f"Your score is {love_score}.")

# print(love_score)
