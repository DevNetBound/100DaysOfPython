import os
# FILE_NAME = os.path.join(
#     os.path.dirname(__file__), 
#     'hello_world.txt'
# )


from pathlib import Path
cd = Path(__file__).parent

# file = open(cd/'hello_world.txt', 'r')
with open(cd/'hello_world.txt', 'r') as file:
    contents = file.read()
    print(contents)
    
# file.close()

# using the 'with open(cd...' when code is done file is auto closed

# write == w, which overwrites everything in the file.
# with open(cd/'hello_world.txt', 'w') as file:
#     file.write("New text.")

# appends == a
# with open(cd/'hello_world.txt', 'a') as file:
#     file.write("\nNew text.")

# using 'w', and name a NEW file name, the 
# code will CREATE the file and WRITE to it
# the text you typed.
# with open(cd/'new_world.txt', 'w') as file:
#     file.write("New text.")