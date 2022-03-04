

# PRE-MADE MENU
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

# PROFIT variable IS MONEY GIVEN TO MACHINE, we start at zero
profit = 0

# RESOURCES dictionary {} variable matches the format of the MENU selections above. 
# See later code to understand why.
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

# This FUNCTION checks if there is enough 'ingredients'(resources) to clear a menu item. 
# This code shows a reason why format matches.
# Notice how this function takes an 'input' called 'order_ingredients' and how its used.
def is_resource_sufficient(order_ingredients):
    """Returns True when order can be made, False if ingredients are insufficient."""
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"​Sorry there is not enough {item}.")
            return False
    return True

# FUNCTION returns total amount 'inserted' into coffee machine. 
# Notice how the variable 'total' uses the 'input' and a multipler to add up each amount of coins.
# And each variable 'total' after the first uses the '+=' to add on to the 'total'
# Then returns 'total' after everything is added up. Nice, clean, and efficient.
# Notice that this function does not need an input.
def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    total = int(input("how many quarters?: ")) * 0.25
    total += int(input("how many dimes?: ")) * 0.1
    total += int(input("how many nickles?: ")) * 0.05
    total += int(input("how many pennies?: ")) * 0.01
    return total

# FUNCTION for checking, similar to ingredient or 'resource' check above, 
# but for monies entered or 'inserted'
# This function takes 2 'inputs', money_received and drink_cost, see 
# how the inputs are used.
def is_transaction_successful(money_received, drink_cost):
    """Return True when the payment is accepted, or False if money is insufficient."""
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Here is ${change} in change.")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False

# This function is used to subtract ingredients from the available 'resources.
# Notice how this function takes 2 inputs, the drink name and the order ingredients.
def make_coffee(drink_name, order_ingredients):
    """Deduct the required ingredients from the resources."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name} ☕️. Enjoy!")




# The coffee machine code that brings everything together is below
# Little code, but A LOT of functions to make everything work.
# Notice how each function is being used together to make this program work.
is_on = True

# a while loop is used, so we need the switch above 'is_on = True' so the program loops 
# until something inside the loop changes 'is_on = False' so the program can stop.
while is_on:
    # start the loop with a question
    choice = input("​What would you like? (espresso/latte/cappuccino): ")
    # add an 'off' switch, notice the result of the off choice is change the is_on to 'False'
    # when someone enters the keyword 'off' this option runs, notice that the 'off' isn't asked for
    # in the 'input' question above. Only options are '(espresso/latte/cappuccino)'
    if choice == "off":
        is_on = False
    # Here we see another "secret" keyword, 'report' which prints out the resources as its shown
    # I tried using a 'for' loop to print this information combined with an 'if' statement, but
    # sometimes just simply using a 'print' statement is sufficient for what we need, no need to
    # overcompicate code.
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")
    # Whats interesting here is that the main part of the CoffeeMachine program is called in from an
    # 'else' statement. Since 'else' statements are usually used when our main options aren't available
    # Here the main option is asked for in the 'else' statement.
    else:
        # We reach this else statement when neither of previous 'if' options match.
        # Here we have a variable drink, which is going to equal a key value pair from the 
        # dictionary 'MENU' . Using the 'choice' input in combined with the 'MENU' we can call
        # the specific 'key:value' pair for the drink we want. The 'key:value' pair will include
        # the ingredients as values to the ('key' a.k.a 'choice') RE-READ this a couple times to 
        # understand it.
        drink = MENU[choice]
        # Here we check if we have enough resources. The very first FUNCTION we called so far.
        # Notice what was provided as an 'input' .. "(drink["ingredients"])"
        if is_resource_sufficient(drink["ingredients"]):
            # If our first function returns 'True' then we go to our next function.
            # Here the function 'process_coins' is called, and we get asked the questions 
            # about how many quarters, dimes, etc, and the 'payment' is equal to the value
            # returned from the 'process_coins()' function. "return total" Go to the def or 
            # 'defined' , def process_coins() to review.
            payment = process_coins()
            # Now after the variable payment has the amount of money we put in we go to our next function
            # Notice that this function includes that very same variable 'payment' as the first 'input' 
            # with the second 'input' "drink["cost"] to compare with. Now if the comparison returns 'True'
            # Then we move to the next line
            if is_transaction_successful(payment, drink["cost"]):
                # The next line is our LAST function called "make_coffee" with its two inputs
                # If everything goes through, the 'resources' dictionary values we deplete
                # and a 'print' statement will be returned with a message of our drink being provided.
                make_coffee(choice, drink["ingredients"])

###### THIS CODE IS SIMPLE, SO THERE IS NO ERROR CHECKING, IF A 'CHOICE' PROVIDED DOES NOT MATCH WITH AN 
###### AVAILABLE COFFEE OPTION WE WILL GET A KEY ERROR. EXAMPLE: If we enter 'black' as a 'choice', instead 
###### of the available options 'espresso/latte/cappuccino' we will get an error. 








