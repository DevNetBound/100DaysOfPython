# 🚨 Don't change the code below 👇
row1 = ["⬜️","⬜️","⬜️"]
row2 = ["⬜️","⬜️","⬜️"]
row3 = ["⬜️","⬜️","⬜️"]
map = [row1, row2, row3]
print(f"{row1}\n{row2}\n{row3}")
position = input("Where do you want to put the treasure? ")
# 🚨 Don't change the code above 👆

#Write your code below this row 👇

# print(position[0])
treasure = [position[0], position[1]]
# print(treasure)
c = int(position[0]) - 1
r = int(position[1]) - 1
# print(r + c)
map[r][c] = " X   "

# solution below

# horizontal = int(position[0]) #2
# vertical = int(position[1]) #3


# selected_row = map[vertical - 1]
# selected_row[horizontal - 1] = "X"

# map[vertical - 1][horizontal -1] = "X"

# 13 will mean '3'rd list and '1'st item in list
# but is 'defined' as "1st" column "3rd" row for visual purposes.
# based on how we see it set up

#Write your code above this row 👆

# 🚨 Don't change the code below 👇
print(f"{row1}\n{row2}\n{row3}")