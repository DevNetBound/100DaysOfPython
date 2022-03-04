from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

# working with classes, we need to assign classes to some name or object
# a 'class' is not a function, so we don't expect to use it like one
# for example: if we did not name an object and tried to use 'report()' it won't work
# or ... CoffeeMaker().report(), which also would not work. Classes need to be assigned FIRST!
waiter = Menu()

barista = CoffeeMaker()

cashier = MoneyMachine()

machine_on = True

while machine_on:
    choice = input(f"What would you like? ({waiter.get_items()}): ").lower()

    if choice == 'off':
        break

    elif choice == 'report':
        barista.report()
        cashier.report()

    else:
        # drink is a 'MenuItem' which means 'waiter.find_drink(choice)' is a 'MenuItem'
        drink = waiter.find_drink(choice)
        # I had to add 'if drink' statement, because anything returned that is not 'False' is 'True'
        if drink:
            if barista.is_resource_sufficient(drink):
                if cashier.make_payment(drink.cost):
                    barista.make_coffee(drink)