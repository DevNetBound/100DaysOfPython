sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
# Don't change code above 👆

# Write your code below:
# sentence_list = [sentence.split(' ')]
# sentence_list = sentence.split(' ')

# the .split() function without an input separates by 'space' or ' ' by default.
# sentence_list = sentence.split()

sentence_dictionary = {
    word:len(word) for word in sentence.split()
}

# print(sentence_dictionary)

result = sentence_dictionary
print(result)

