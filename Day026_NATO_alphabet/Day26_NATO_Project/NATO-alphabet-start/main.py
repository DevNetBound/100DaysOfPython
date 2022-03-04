# REMEMBER TO USE the 'cd' command in the terminal to navigate to the working directory for 
# this code to work, otherwise we will get the 
# FileNotFoundError: [Errno 2] No such file or directory: 'nato_phonetic_alphabet.csv' error...
# Especially since we are using VSCode for our IDE

# student_dict = {
#     "student": ["Angela", "James", "Lily"], 
#     "score": [56, 76, 98]
# }

# #Looping through dictionaries:
# for (key, value) in student_dict.items():
#     #Access key and value
#     pass

# import pandas
# student_data_frame = pandas.DataFrame(student_dict)

# #Loop through rows of a data frame
# for (index, row) in student_data_frame.iterrows():
#     #Access index and row
#     #Access row.student or row.score
#     pass

# # Keyword Method with iterrows()
# # {new_key:new_value for (index, row) in df.iterrows()}

# #TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}

# #TODO 2. Create a list of the phonetic code words from a word that the user inputs.

import pandas

# csv files are automatically made into data frames
csv_file = pandas.read_csv('nato_phonetic_alphabet.csv')

# NATO_dictionary = {
#     index:row for (index, row) in csv_file.iterrows()
# }

# NATO_dictionary = {
#     letter:code for (letter, code) in csv_file.iterrows()
# }

NATO_dictionary = {
    row.letter:row.code for (index, row) in csv_file.iterrows()
}

# REMEMBER
# # Loop through a data frame
# for (key, value) in student_data_frame.items():
#     print(value)
# KEEP IN MIND THAT
# the 'key' is the index number... and the 'value' will be the titles of the columns...

# print(csv_file)
print(NATO_dictionary)

game_on = True

while game_on:
    input_text = input('Enter something: ').upper()

    # result = [NATO_dictionary for letter in input_text if letter == NATO_dictionary]
    result = [NATO_dictionary[letter] for letter in input_text if letter in NATO_dictionary]

    print(result)


