from os import system
from art import logo

def clear():
    system("cls || clear")

print(logo)

def add(n1, n2):
  return n1 + n2
def subtract(n1, n2):
  return n1 - n2
def multiply(n1, n2):
  return n1 * n2
def divide(n1, n2):
  return n1 / n2

operations = {
  "+": add,
  "-": subtract,
  "*": multiply,
  "/": divide,
}

# function = operations[""]
# function(0, 0)
calculator_power = True

while calculator_power:
    num1 = int(input("First number: "))
    num2 = int(input("Second number: "))
    print(f"The numbers inputted are {num1} and {num2} .")
    for op in operations:
        function = operations[op]
        answer = function(num1, num2)
        print(answer)
    should_continue = input('Do you want to continue? \n').lower()
    if should_continue == 'no':
        calculator_power = False
    else:
        clear()
        continue
    

