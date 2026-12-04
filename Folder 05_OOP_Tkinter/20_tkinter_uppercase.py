# Program 20: Tkinter program to convert input to uppercase
# Author: Ajay

from tkinter import *

def convert_to_upper():
    text = entry.get()
    result_label.config(text=text.upper())

root = Tk()
root.title("Uppercase Converter")
root.geometry("300x200")

Label(root, text="Enter Text:", font=("Arial", 12)).pack(pady=10)

entry = Entry(root, width=30)
entry.pack(pady=5)

Button(root, text="Convert to Uppercase", command=convert_to_upper, bg="lightgreen").pack(pady=10)

result_label = Label(root, text="", font=("Arial", 12, "bold"), fg="blue")
result_label.pack(pady=10)

root.mainloop()