alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

def try_again():
    rewind = input("Would you like to try again? ").lower()
    if rewind == "y":
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
        text = input("Type your message:\n").lower()
        shift = int(input("Type the shift number:\n"))
        caesar(direction, text, shift)
        try_again()
    else:
        pass

#TODO-1: Combine the encrypt() and decrypt() functions into a single function called caesar(). 

def caesar(iidirection, iitext, iishift):
    itext = ""
    for letter in iitext:
        position = alphabet.index(letter)
        if iidirection == "decode":
            new_position = position - (iishift % 26)
            if new_position >= 26 :
                new_position = new_position % 26
                new_position = (new_position * -1)
        elif iidirection == "encode":
            new_position = position + (iishift % 26)
            if new_position >= 26 :
                new_position = new_position % 26
        else:
            print("Invalid input!")
            break
        itext += alphabet[new_position]
    print(f"The decoded text is {itext}")

#TODO-2: Call the caesar() function, passing over the 'text', 'shift' and 'direction' values.
caesar(direction, text, shift)

try_again()


