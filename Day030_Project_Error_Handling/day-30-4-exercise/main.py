from email import message
from tkinter import *
from random import choice, randint, shuffle
from tkinter import messagebox
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password():
    input_pw.delete(0, 'end')
    #Password Generator Project
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    # nr_letters = randint(8, 10)
    # nr_symbols = randint(2, 4)
    # nr_numbers = randint(2, 4)

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    # for char in range(nr_letters):
    #     password_list.append(choice(letters))

    # for char in range(nr_symbols):
    #     password_list += choice(symbols)

    # for char in range(nr_numbers):
    #     password_list += choice(numbers)

    shuffle(password_list)
    pw = "".join(password_list)

    input_pw.insert(0, pw)
    pyperclip.copy(pw)

    # password = ""
    # for char in password_list:
    #     password += char

    # for _ in range(randint(6, 9)):
    #     rl = letters[randint(0, len(letters)-1)]
    #     passwordlist.append(rl)
    # for _ in range(randint(6, 9)):
    #     rn = numbers[randint(0, len(numbers)-1)]
    #     passwordlist.append(rn)
    # for _ in range(randint(6, 9)):
    #     rs = symbols[randint(0, len(symbols)-1)]
    #     passwordlist.append(rs)
    # shuffle(passwordlist)
    # for i8 in passwordlist:
    #     pw += i8
    # return input_pw.insert(0, pw)
# ---------------------------- SAVE PASSWORD ------------------------------- #
from pathlib import Path
cd = Path(__file__).parent

def save_pw():
    website = input_website.get()
    email = input_user_email_name.get()
    pw = input_pw.get()
    # save_text = f"\n{website} | {email} | {pw}"
    new_data = {
        website: {
            "email": email,
            "password": pw,
        }
    }

    # messagebox.showinfo(title='Title', message='Message')

    if len(website) == 0 or len(pw) == 0:
        messagebox.showinfo(title='Oops', message="Please don't leave any fields empty!")
    else:
        # is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered:\nEmail: {email} \nPassword: {pw}\nIs it ok to save?")
        # if is_ok:
        try:
            with open(cd/'data.json', 'r') as file:
                # json.dump(new_data, file, indent=4)
                # file.write(f"\n{website} | {email} | {pw}")
                
                #Reading old data
                data = json.load(file)

                #Updating old data with new data
                data.update(new_data)
                # print(data)

        except FileNotFoundError:
            with open(cd/"data.json", 'w') as file:
                #Saving updated data
                json.dump(new_data, file, indent=4)
        
        else:
            with open(cd/"data.json", 'w') as file:
                #Saving updated data
                json.dump(data, file, indent=4)
        
        finally:
            input_website.delete(0, 'end')
            input_pw.delete(0, 'end')


def find_pw():
    try:
        with open(cd/'data.json', 'r') as file:
                #Reading old data
                data = json.load(file)
                # print(data)
        item = input_website.get()
        messagebox.showinfo(title="Search", message=f"{item}\nUsername: {data[item]['email']}\nPassword: {data[item]['password']}")
    except FileNotFoundError as error_message:
        messagebox.showinfo(title="Search", message=f"No data file found.\nPlease add a username and password.")
    except KeyError as error_message:
        messagebox.showinfo(title="Search", message=f"No details for {error_message} exists.")
    else:
        pass
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

#IMAGE
canvas = Canvas(width=200, height=200, highlightthickness=0)
logo_img = PhotoImage(file=cd/"logo.png")
# the x and y position for the CENTER of the image is 100, 100.. 
# This is not the 'size' or 'dimensions'
canvas.create_image(100, 100, image=logo_img)
# canvas.grid(column=1, row=1)
# canvas.pack()

#LABELS
label_website = Label(text="Website:",)
label_user_email_name = Label(text="Email/Username:", )
label_pw = Label(text="Password:", )

#ENTRYS
# input_website = Entry(width=51)
input_website = Entry(width=32)
input_user_email_name = Entry(width=51)
input_pw = Entry(width=32)

#BUTTONS
gen_pw_b = Button(text="Generate Password", command=password)
add_b = Button(text='Add', width=43, command=save_pw)
search_b = Button(text="Search", width=14, command=find_pw)

#LOCATIONS
canvas.grid(column=1, row=0)

label_website.grid(column=0, row=1, sticky='e')
input_website.grid(column=1, row=1, columnspan=2, sticky='w')
input_website.focus()
search_b.grid(column=2, row=1)

label_user_email_name.grid(column=0, row=2, sticky='e')
input_user_email_name.grid(column=1, row=2, columnspan=2, sticky='w')
input_user_email_name.insert(0, "email@email.com")

label_pw.grid(column=0, row=3, sticky='e')
input_pw.grid(column=1, row=3, sticky='w')
gen_pw_b.grid(column=2, row=3, sticky='w')

add_b.grid(column=1, row=4, columnspan=2, sticky='w')














window.mainloop()