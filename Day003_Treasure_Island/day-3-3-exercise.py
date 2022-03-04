# 🚨 Don't change the code below 👇
year = int(input("Which year do you want to check? "))
# 🚨 Don't change the code above 👆

#Write your code below this line 👇

if year % 4 == 0:
  if year % 100 != 0:
    print("This is a leap year.")
  elif year % 100 == 0:
    if year % 400 == 0:
      print("This is a LEAP year!")
    else:
      print("This is NOT a leap year.")
else:
  print("This is NOT a leap year.\n")

# Mine is a little different above, but I still reached the same result.

# Solution below

# if year % 4 == 0:
#     if year % 100 == 0:
#         if year % 400 == 0:
#             print("Leap year.")
#         else:
#             print("Not leap year.")
#     else:
#         print("Leap year.")
# else:
#     print("Not leap year.")