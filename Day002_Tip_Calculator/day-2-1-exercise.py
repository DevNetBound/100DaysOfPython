# 🚨 Don't change the code below 👇
two_digit_number = input("Type a two digit number: ")
# 🚨 Don't change the code above 👆

####################################
#Write your code below this line 👇

answer = 0
index = 0
equation = []

def calc(a, b):
    # the 'equation' variable is a list
    # what the '.join' does is uses the separator in front of it " ' + ' "
    # and separates each item in the list with that separator
    # then I concatonated the equal sign ' =' with a space in front
    # to the equation to end it off 
    # I also concatonated the answer at the end as well
    # by using the '+' sign

    print(f"{' + '.join(a) + ' = ' + str(b)}\n{b}")
    # I had to convert 'answer' to a string because
    # we can only concatonate strings, not integers

for digit in two_digit_number:
    answer += int(digit)
    equation += str(two_digit_number[index])
    index += 1

# calc(equation, answer)
print(answer)
