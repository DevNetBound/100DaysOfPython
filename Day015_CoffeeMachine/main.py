import os
from DATA import MENU


def clear():
    os.system('clear || clear')


def print_report():
    for i in coffeeMachine['ingredients']:
        if i == 'water' or i == 'milk':
            print(f"{i}: {coffeeMachine['ingredients'][i]}ml")
        else:
            print(f"{i}: {coffeeMachine['ingredients'][i]}g")
    for i in coffeeMachine['cash']:
        print(f"{i}: ${coffeeMachine['cash'][i]}")


def insert_coins():
    print("Please insert coins.")
    quarters = int(input("How many quarters?: "))
    dimes = int(input("How many dimes?: "))
    nickels = int(input("How many nickels?: "))
    pennies = int(input("How many pennies?: "))
    quarters *= 0.25
    dimes *= 0.10
    nickels *= 0.05
    pennies *= 0.01
    total = quarters + dimes + nickels + pennies
    return total


def check_ingredients(drink):
    if MENU[drink]['ingredients']['water'] > coffeeMachine['ingredients']['water']:
        print(f"Not enough water for {drink}. ${coffeeMachine['cash']['money']} returned.")
        return False
    elif MENU[drink]['ingredients']['coffee'] > coffeeMachine['ingredients']['coffee']:
        print(f"Not enough coffee for {drink}. ${coffeeMachine['cash']['money']} returned.")
        return False
    elif MENU[drink]['cost'] > coffeeMachine['cash']['money']:
        print(f"Not enough money for {drink}. ${coffeeMachine['cash']['money']} returned.")
        return False
    else:
        return True


def change(drink):
    global coffeeMachine
    coffeeMachine['ingredients']['water'] = coffeeMachine['ingredients']['water'] - MENU[drink]['ingredients']['water']
    if drink != 'espresso':
        coffeeMachine['ingredients']['milk'] = coffeeMachine['ingredients']['milk'] - MENU[drink]['ingredients']['milk']
    coffeeMachine['ingredients']['coffee'] = coffeeMachine['ingredients']['coffee'] - MENU[drink]['ingredients']['coffee']
    total = coffeeMachine['cash']['money'] - MENU[drink]['cost']
    return total


coffeeMachine = {
    'ingredients': {
        'water': 300,
        'milk': 200,
        'coffee': 100,
    },
    'cash': {
        'money': 0,
        'bank': 0,
    },
}

machine_on = True

while machine_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    # (TURNS # into a STR) coffeeMachine['cash']['money'] = "{:.2f}".format(insert_coins())
    # (KEEPS # as a FLOAT) coffeeMachine['cash']['money'] = round(insert_coins(), 2)
    # print(type(coffeeMachine['cash']['money']))
    # print(coffeeMachine['cash']['money'])

    if choice == 'report':
        print_report()
    elif choice == 'espresso':
        coffeeMachine['cash']['money'] = round(insert_coins(), 2)
        if check_ingredients('espresso') == True:
            coffeeMachine['cash']['bank'] += MENU['espresso']['cost']
            print(f"Here is {change('espresso')} in change.")
        pass
    elif choice == 'latte':
        coffeeMachine['cash']['money'] = round(insert_coins(), 2)
        if check_ingredients('latte'):
            coffeeMachine['cash']['bank'] += MENU['latte']['cost']
            print(f"Here is {change('latte')} in change.")
        pass
    elif choice == 'cappuccino':
        coffeeMachine['cash']['money'] = round(insert_coins(), 2)
        if check_ingredients('cappuccino'):
            coffeeMachine['cash']['bank'] += MENU['cappuccino']['cost']
            print(f"Here is {change('cappuccino')} in change.")
        pass
    else:
        print(f"Invalid selection. ${coffeeMachine['cash']['money']} returned.")

    coffeeMachine['cash']['money'] = 0