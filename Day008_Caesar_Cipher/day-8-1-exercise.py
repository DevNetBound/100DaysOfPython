#Write your code below this line 👇
from math import ceil

# number of cans = (wall height ✖️ wall width) ÷ coverage per can
def paint_calc(height, width, cover):
    cans = height * width / cover
    cans = ceil(cans)
    print(f"You will need {cans} paint cans.")

#Write your code above this line 👆
# Define a function called paint_calc() so that the code below works.   

# 🚨 Don't change the code below 👇
test_h = int(input("Height of wall: "))
test_w = int(input("Width of wall: "))
coverage = 5
paint_calc(height=test_h, width=test_w, cover=coverage)
