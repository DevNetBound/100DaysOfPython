# Write your code below this line 👇

print('Hello World!')
#printerPWR is short for printer power
#when printerPWR variable equals True the 'while' loop keeps going
printerPWR = True

#the function printer is defined here aka created
def printer():
  words = input('What would you like to print? ')
  print(words)

#the while loop starts below
while printerPWR == True:
  # the 'def' or 'defined' function 'printer' is activated
  printer()

  #Its named TryAgain as a reference to the question.
  TryAgain = input('Would you like to print again? ')
  
  #choices below
  #python reads it from top to bottom
  #it goes from if to elif to else
  if TryAgain == "no":
    print("No")
    #if someone types 'no' the printerPWR variable is changed to False
    #so the loop should end after the last line of code
    printerPWR = False
  
  #below the elif and else result in the same thing
  #the loop continues, since the 'TryAgain' input did not equal 'no'
  elif TryAgain == "yes":
    print("Yes")

  else:
    print("I don't know!")
    #the word 'pass' is just a placeholder
    pass
