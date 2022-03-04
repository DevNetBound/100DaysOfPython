# 🚨 Don't change the code below 👇
age = input("What is your current age?")
# 🚨 Don't change the code above 👆

#Write your code below this line 👇

#the variables below changes the given age to days, weeks, etc.
days = int(age)*365
weeks = int(age)*52
months = int(age)*12
years = int(age)*1

#the code below changes whatever 'a' is provided as into days, weeks, months etc. and calculates a difference between the two, then prints the results in a nice sentence
def time_left(a):
    days_left = (a*365)-days
    weeks_left = (a*52)-weeks
    months_left = (a*12)-months
    years_left = (a*1)-years
    print(
        f" You have {days_left} days, {weeks_left} weeks, and {months_left} months left."
        # extra code for years below
        # and \n{years_left} years left. 
        )
# other variables below
# old_age = int(input("How old do you expect to live? "))
#the variable 'old_age' would have taken the placeholder of 'a' from above

time_left(90)

