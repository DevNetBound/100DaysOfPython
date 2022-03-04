total = 0

for number in range(1, 101):
    total += 1
    # print(total)
    if total % 5 == 0 and number % 3 == 0:
        print("FizzBuzz")
    elif total % 5 == 0:
        print("Buzz")
    elif total % 3 == 0:
        print("Fizz")
    else:
        print(total)

#solution is below 

# for number in range(1, 101):
#     if number % 3 == 0 and number % 5 == 0:
#         #Divisible by 3 and 5
#         print("FizzBuzz")
#     elif number % 3 == 0:
#         #Divisible by 3
#         print("Fizz")
#     elif number % 5 == 0:
#         #Divisible by 5
#         print("Buzz")
#     else:
#         print(number)
