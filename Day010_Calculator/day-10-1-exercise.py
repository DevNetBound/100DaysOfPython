from os import system

def clear():
    system("cls || clear")

def is_leap(typed_year):
  if typed_year % 4 == 0:
    if typed_year % 100 == 0:
      if typed_year % 400 == 0:
        return True
      else:
        return False
    else:
      return True
  else:
    return False

def days_in_month(typed_year, typed_month):
    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if (is_leap(typed_year) == True) and (typed_month == 2):
        return 29
    else:
        return month_days[typed_month - 1]

def next_leap(typed_year):
    leap_year = typed_year
    if is_leap(leap_year):
        return leap_year
    else:
        while not is_leap(leap_year):
            leap_year += 1
        return leap_year
    
# in the above DEFined functions, 'typed_year- is a placeholder for
# what is expected to be placed in the parameter
# below we see that the variable 'year' is in the place of 'typed_year' from 
# the defined function above

clear()        

#🚨 Do NOT change any of the code below 
year = int(input("Enter a year: "))
month = int(input("Enter a month: "))
days = days_in_month(year, month)
print(days)
#🚨 Do NOT change any of the code above

print(next_leap(year))
