# 🚨 Don't change the code below 👇
height = input("enter your height in m: ")
weight = input("enter your weight in kg: ")
# 🚨 Don't change the code above 👆

#Write your code below this line 👇

def bmi(a, b):
    print(
        int(
            float(b)/float(a)**2
        )
    )

bmi(height, weight)