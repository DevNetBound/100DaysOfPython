#Password Generator Project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters= int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#Eazy Level - Order not randomised:
#e.g. 4 letter, 2 symbol, 2 number = JduE&!91


#Hard Level - Order of characters randomised:
#e.g. 4 letter, 2 symbol, 2 number = g^2jk8&P

lengthofpassword = nr_letters + nr_numbers + nr_symbols
passwordlist = []
pw = ''

for a in range(nr_letters):
  rl = letters[random.randint(0, len(letters)-1)]
  passwordlist.append(rl)
for b in range(nr_numbers):
  rn = numbers[random.randint(0, len(numbers)-1)]
  passwordlist.append(rn)
for c in range(nr_symbols):
  rs = symbols[random.randint(0, len(symbols)-1)]
  passwordlist.append(rs)

# Here we see the random letters, numbers, and symbols.
# In that order in the list.
# Later we can compare the print statements with the 'shuffled' list.
print(passwordlist)

# Here we shuffle the list.
random.shuffle(passwordlist)

# Below here we print the list after it has been shuffled.
print(passwordlist)

# Concatonating the characters from the list to make a full password.
for i8 in passwordlist:
    print(f"Over here I see {pw}")
    pw += i8
    print(f"Here I see {i8}")

# Just checking if we have the correct length.
if len(pw) == lengthofpassword:
    print(f"Your password is {pw}")

# answer below

#Easy level

# password = ''

# for char in range(1, nr_letters + 1):
#     password += random.choice(letters)

# for char in range(1, nr_numbers + 1):
#     password += random.choice(numbers)

# for char in range(1, nr_symbols + 1):
#     password += random.choice(symbols)

# print(password)


# Hard level

# password_list = []
#
# for char in range(1, nr_letters + 1):
#     password_list.append(random.choice(letters))
#
# for char in range(1, nr_numbers + 1):
#     password_list.append(random.choice(numbers))
#
# for char in range(1, nr_symbols + 1):
#     password_list.append(random.choice(symbols))
#
# print(password_list)
# random.shuffle(password_list)
# print(password_list)
#
# password = ''
# for char in password_list:
#     password += char
#
# print(f"You password is: {password}")





