#Step 3

import random
word_list = ["aardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
word_length = len(chosen_word)

#Testing code
print(f'Pssst, the solution is {chosen_word}.')

#Create blanks
display = []
for _ in range(word_length):
    display += "_"

#TODO-1: - Use a while loop to let the user guess again. The loop should only stop once the user has guessed all the letters in the chosen_word and 'display' has no more blanks ("_"). Then you can tell the user they've won.

#my comment# I simply added "while '_' in display:" then I tabbed everything below it to the left.
while "_" in display:
    guess = input("Guess a letter: ").lower()

#Check guessed letter
    for position in range(word_length):
        letter = chosen_word[position]
        print(f"Current position: {position}\n Current letter: {letter}\n Guessed letter: {guess}")
        if letter == guess:
            display[position] = letter

    print(display)
#my comment# Notice that in the above code, everything below the 'while' loop is tabbed to the right.
#my comment# Below I put a conditional statement if the 'while' loop ends for whatever reason.

if "_" not in display:
    print("You win!")
elif "_" in display:
    print("You lose!")

#my comment# while loops must always be accompanied by 'switches' or variables defined outside of loop.
#my comment# such as 'end_of_game = False' and using the above example "if '_' not in display:" then the 
#my comment# 'switch' should change from False to True inside the loop to break out of it.
#my comment# For example: at the bottom of the loop "if '_' not in display: end_of_game = True"

#my comment# My solution works as well, however, the game needs to end early or break out of the loop early
#my comment# if the player guesses wrong too many times, this is where the switch makes more sense.
#my comment# In my code above, the 'while' loop ends when there are no more 'blanks', but the game should 
#my comment# end when the player guesses wrong too many times. Which is the purpose of having a 'switch'.
#my comment# 'switch' used like a light switch. 'on' and 'off'