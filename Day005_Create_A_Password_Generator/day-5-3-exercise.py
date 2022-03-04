# #For loop with Range
# for number in range(1, 11, 2):
#     print(number)

# total = 0
# for number in range(1, 101):
#     total += number
# print(total)

total = 0
for number in range(0, 101, 2):
    total += number
    print(number)
    print(f"The total is {total}.")
if total % 2 == 0:
    total += 1
print(total)

# solution below

# total = 0
# for number in range(2, 101, 2):
#     total += number
# print(total)