from tkinter import *
import datetime

win = Tk()
win.geometry("400x400")
win.title("Age Calculator App")

frame = Frame(master=win, width=380, height=200, bg="blue", relief=RAISED, bd=5)
frame.pack()

label = Label(master=frame, text="Age Calculator", relief=RAISED, bd=2)
label.place(x=5, y=0)

name_label = Label(master=frame, text="Name:", relief=RAISED, bd=2)
day_label = Label(master=frame, text="Day:", relief=RAISED, bd=2)
month_label = Label(master=frame, text="Month:", relief=RAISED, bd=2)
year_label = Label(master=frame, text="Year:", relief=RAISED, bd=2)

name_entry = Entry(master=frame, relief=RAISED, bd=2, fg="blue")
day_entry = Entry(master=frame, relief=RAISED, bd=2, fg="blue")
month_entry = Entry(master=frame, relief=RAISED, bd=2, fg="blue")
year_entry = Entry(master=frame, relief=RAISED, bd=2, fg="blue")

text_box = Text(win, fg="blue", relief=RAISED, bd=2, width=40, height=5)

def calculate():
    try:
        name = name_entry.get()
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        today = datetime.date.today()

        age_years = today.year - year
        age_months = today.month - month
        age_days = today.day - day

        if age_days < 0:
            age_months -= 1
            age_days += 30  

        if age_months < 0:
            age_years -= 1
            age_months += 12

        text_box.delete("1.0", END)
        text_box.insert("1.0", f"{name}, you are {age_years} years, {age_months} months, and {age_days} days old.")

    except:
        text_box.delete("1.0", END)
        text_box.insert("1.0", "Invalid input. Please enter valid numbers.")

button = Button(master=frame, text="Calculate?", relief=RAISED, fg="blue", bd=2, command=calculate)

name_label.place(x=5, y=25)
day_label.place(x=5, y=50)
month_label.place(x=5, y=75)
year_label.place(x=5, y=100)

name_entry.place(x=70, y=25)
day_entry.place(x=70, y=50)
month_entry.place(x=70, y=75)
year_entry.place(x=70, y=100)

button.place(x=100, y=150)
text_box.pack(pady=10)

win.mainloop()