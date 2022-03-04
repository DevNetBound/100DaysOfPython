import random

# random_integer = random.randint(1, 10)
# print(random_integer)

# # 0.00000000 - 0.99999999...
# random_float = random.random()
# print(random_float)

# # random_float * 5
# randomFloat = random.random() * 5
# print(randomFloat)

# love_score = random.randint(1, 100)
# print(f"Your love score is {love_score}")

heads_tails = random.randint(0, 1)
if heads_tails == 1:
    print("The coin is flipped and you got... Heads!")
elif heads_tails == 0:
    print("The coin is flipped and you got... Tails!")
else:
    print("The coin fell on its SIDE! Not heads or tails.")


# solution below

# import random

# random_side = random.randint(0, 1)
# if random_side == 1:
#     print("Heads")
# else:
#     print("Tails")
