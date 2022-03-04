#Write your code below this line 👇

def prime_checker(number):
    for digit in range(2, number):
        remainder = number % digit
        if remainder == 0:
            print(digit)
            print("This number is not prime.")
            break
        else:
            pass
    if remainder != 0:
        print(digit)
        print("This number is prime.")
    else:
        pass

#Write your code above this line 👆
    
#Do NOT change any of the code below👇
n = int(input("Check this number: "))
prime_checker(number=n)



