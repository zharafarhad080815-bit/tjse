#Create a user registration form with Tkinter! Students will learn to build a login interface with text input fields, password masking, button functionality, and message display. Perfect for understanding form creation and user interaction in GUI applications.
from tkinter import *


root = Tk()
root.title("Login App")
root.geometry("400x300")

# Create labels and entry fields
Label(root, text="Username:").grid(row=0, column=0, padx=10, pady=10)
nameEntry = Entry(root)
nameEntry.grid(row=0, column=1, padx=10, pady=10)

Label(root, text="Password:").grid(row=1, column=0, padx=10, pady=10)
passwordEntry = Entry(root, show="*")
passwordEntry.grid(row=1, column=1, padx=10, pady=10)
def display_info():
    username = nameEntry.get()
    password = passwordEntry.get()
    textLabel.delete(1.0, END)
    textLabel.insert(END, f"Username: {username}\nPassword: {password}")
# Create login button
Button(root, text="Login",command= display_info).grid(row=2, column=1, pady=10)
textLabel = Text(root, height=5, width=30)
textLabel.grid(row=3, column=0, columnspan=2, padx=10, pady=10)
root.mainloop()