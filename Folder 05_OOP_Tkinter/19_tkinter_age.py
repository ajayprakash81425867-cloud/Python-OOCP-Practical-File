# Program 19: Tkinter program to calculate age from Date of Birth
# Author: Ajay

from tkinter import *
from datetime import date

def calculate_age():
    try:
        birth_year = int(entry_year.get())
        birth_month = int(entry_month.get())
        birth_day = int(entry_day.get())
        
        today = date.today()
        age = today.year - birth_year - ((today.month, today.day) < (birth_month, birth_day))
        
        result_label.config(text=f"Your Age is: {age} years")
    except ValueError:
        result_label.config(text="Please enter valid numbers!")

root = Tk()
root.title("Age Calculator")
root.geometry("300x250")

Label(root, text="Enter Date of Birth", font=("Arial", 12, "bold")).pack(pady=10)

Label(root, text="Year (YYYY):").pack()
entry_year = Entry(root)
entry_year.pack()

Label(root, text="Month (MM):").pack()
entry_month = Entry(root)
entry_month.pack()

Label(root, text="Day (DD):").pack()
entry_day = Entry(root)
entry_day.pack()

Button(root, text="Calculate Age", command=calculate_age, bg="lightblue").pack(pady=10)

result_label = Label(root, text="")
result_label.pack()

root.mainloop()