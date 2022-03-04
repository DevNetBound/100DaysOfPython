#Write your code below this line 👇

def prime_checker(number):
    for digit in range(2, number):
        remainder = number % digit
        if remainder == 0:
            # print(digit)
            # print("This number is not prime.")
            number = int(number / digit)
            # print(f"The new number is {number}")
            return prime_checker(number)
        else:
            pass
    if remainder != 0:
        print(f"This is the final digit: '{digit}'")
        print(f"This is the final number: '{number}'")
        print(f"The number '{number}' is prime.")
    else:
        pass


#Write your code above this line 👆
    
#Do NOT change any of the code below👇
n = int(input("Check this number: "))
prime_checker(number=n)



