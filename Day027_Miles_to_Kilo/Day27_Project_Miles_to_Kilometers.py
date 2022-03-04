from tkinter import *

window = Tk()
window.title("Miles to Km Converter")
window.config(padx=50, pady=20)

#Entry
input_in_miles = Entry(width=10)

#Labels
label_is_equal = Label(text="is equal to", font=("Arial", 12, "bold"))
label_Miles = Label(text="Miles", font=("Arial", 12, "bold"))
label_Km = Label(text="Km", font=("Arial", 12, "bold"))
label_covert_to_km = Label(text="0", font=("Arial", 12, "bold"))

#Location
label_is_equal.grid(column=0, row=1)
label_Miles.grid(column=2, row=0)
label_Km.grid(column=2, row=1)

input_in_miles.grid(column=1, row=0)
label_covert_to_km.grid(column=1, row=1)

#Button
def action():
    miles=int(input_in_miles.get())
    kilometers=miles*1.609
    rounded_km=round(kilometers)
    label_covert_to_km.config(text=rounded_km)


button = Button(text="Click Me", command=action)
button.grid(column=1, row=2)




















window.mainloop()