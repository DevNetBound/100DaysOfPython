#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

# reference was 
# \Documents\100daysofpython\Day024\Day24_Project_Mail_Merge\Mail+Merge+Project+Start\Mail Merge Project Start>   

# FIRST ///// GET THE NAMES INTO A LIST!
with open("./Input/Names/invited_names.txt", mode='r') as attendees:
    # 'readlines' with a '-1', which gets all lines, as an item into a list
    names = attendees.readlines(-1)
    # make a 'for' loop that uses 'index #s' to cycle through list 'names'
    for i in range(0, len(names)):
        # use the strip function to remove the '\n' characters from next to the names
        # and save it at the same index
        names[i] = names[i].strip("\n")
    print(names)

# now we have a clean list of names to work with
# that was pulled from a file called 'invited_names.txt'

# SECOND ///// GET THE MESSAGE INTO A LIST!

with open("./Input/Letters/starting_letter.txt") as letters:
    new_letter = letters.readlines(-1)
    # print(new_letter)


# THIRD /////cycle through letter and replace [name] with a name
# FIRST TRY
# def name_changer(new_letter, names):
#     for n in range(0, len(names)):
#         for i in range(0, len(new_letter)):
#             new_letter[i] = new_letter[i].replace('[name]', names[n])
#     return new_letter

# SECOND TRY
def name_changer(letter, name):
    invitation = []
    invitation.extend(letter)
    for i in range(0, len(letter)):
        invitation[i] = invitation[i].replace('[name]', name)
    return invitation

# THIRD TRY
# def letter_changer(letter, name):
#     a_let = name_changer(letter, name)
#     return a_let
    
# for n in range(0, len(names)):
#     print(letter_changer(new_letter, names[n]))

# FOURTH TRY
def letter_changer(letter, name_list):
    for n in range(0, len(name_list)):
        invite = name_changer(letter, name_list[n])
        for i in invite:
            with open(f'./Output/{name_list[n]}_invite.txt', mode='a') as i_letter:
                i_letter.write(i)


letter_changer(new_letter, names)



# print(name_changer(new_letter, names))
    
