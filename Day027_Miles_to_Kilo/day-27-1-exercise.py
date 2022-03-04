import tkinter

window = tkinter.Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=300)

#Label

my_label = tkinter.Label(text="I Am a Label", font=("Arial", 24, "bold"))
# my_label.pack(side='left')
# my_label.pack(expand=True)
my_label.pack()

# something new: editing the object like its a dictionary!!!
my_label['text'] = 'New Text'
my_label.config(text='New Text')

#Button

from tkinter import * 
# the above means instead of 'tkinter.Button()' we
# can use 'Button()' instead
def button_clicked():
    print("I got clicked.")
    # my_label['text'] = 'Something Else.'
    # my_label['text'] = input.get()
    my_label.config(text = input.get())



# button = tkinter.Button
button = Button(text='Click Me', command=button_clicked)
button.pack()

#Entry

# input = Entry()
input = Entry(width = '10')

input.pack()
# input.get()
# import turtle

# tim = turtle.Turtle()
# tim.write("Some Text", font=("Times New Roman", 80, 'bold'))

# turtle.Turtle()


window.mainloop()

