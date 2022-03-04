
student_dict = {
    "student": ['Angela', ' James', 'Lily'],
    "score": [56, 76, 98]
}

# Looping through dictionaries
# for (key, value) in student_dict.items():
#     print(value)

import pandas
student_data_frame = pandas.DataFrame(student_dict)
print(student_data_frame)

# # Loop through a data frame
# for (key, value) in student_data_frame.items():
#     print(value)


# Loop through rows of a data frame
for (index, row) in student_data_frame.iterrows():
    if row.student == "Angela":
        # print(row.score)
        pass

# {new_key:new_value for (key, value) in dict.items()}

# {new_key:new_value for (index, row) in df.iterrows()}

# TODO 1. Create a dictionary in this format:

# {'A': 'Alpha', 'B': 'Bravo'}

# TODO 2. Create a list of phonetic code words that the user inputs.
