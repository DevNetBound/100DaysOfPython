from random import choice, randint
from os import system

def clear():
    system("cls || clear")

attempts = 0
difficulty = ''
number = 0
guess = 0

def welcome():
    print("I'm thinking of a number between 1 and 100.")

# level sets number of attempts
def level():
    global attempts
    global difficulty
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

    if difficulty == 'easy':
        attempts = 10
    elif difficulty == 'hard':
        attempts = 5

# random sets the secret number
def randomNumber():
    global number
    number = randint(1, 100)
    print(number)

# guess the number
def guess_time():
    global guess
    guesstime = True

    while guesstime == True:
        guess = (input("Make a guess: "))
        if guess == '':
            print("Try again.")
        elif int(guess) in range(1, 100):
            guess = int(guess)
            guesstime = False
            break
        else:
            return guess_time()

# this compares the guess and number
def guess_check(num):
    if num < number:
        print("Too low.")
    elif num > number:
        print("Too high.")
    elif num == number: 
        return

def play_game():
    global guess
    global attempts

    game_on = True

    while game_on:
        guess_time()
        if guess_check(guess) == 1:
            print("You Win.")
            game_on = False
            return 0
        elif attempts > 1:
            attempts -= 1
            print("Guess again.")
            print(f"You have {attempts} remaining to guess the number.")
            play_game()
        else:
            print("You lose.")
            game_on = False
            return


welcome()
level()
randomNumber()
play_game()
