import tkinter as tk
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import json
import string

FILE_PATH = "data.json"


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate():
    """Generates a random password, sets it in the password entry, and copies it to clipboard."""
    letters = string.ascii_letters
    numbers = string.digits
    symbols = '!#$%&()*+'

    # Randomly pick letters, numbers, symbols
    password_list = [choice(letters) for _ in range(randint(8, 10))]
    password_list += [choice(numbers) for _ in range(randint(2, 4))]
    password_list += [choice(symbols) for _ in range(randint(2, 4))]
    shuffle(password_list)

    # Combine list into a string and set it in the entry widget
    password = "".join(password_list)
    password_var.set(password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    """Saves the website, email, and password to the JSON file."""
    website = website_var.get()
    email = email_var.get()
    password = password_var.get()

    new_data = {
        website: {
            "email": email,
            "password": password
        }
    }

    if not website or not email or not password:
        messagebox.showerror(title="Empty fields", message="No field should be left empty, please try again.")
        return

    try:
        # Load existing data
        with open(FILE_PATH, "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        # If file does not exist or is empty, create it with new_data
        with open(FILE_PATH, "w") as file:
            json.dump(new_data, file, indent=4)
    else:
        if website in data:
            messagebox.showwarning(title=website, message="This website was already saved.")
        else:
            data.update(new_data)
            with open(FILE_PATH, "w") as file:
                json.dump(data, file, indent=4)
    finally:
        # Clear the website and password entry fields
        website_entry.delete(0, "end")
        password_entry.delete(0, "end")


# ---------------------------- SEARCH WEBSITE ------------------------------- #
def search():
    """Searches for a website in the JSON file and shows login info if found."""
    website = website_var.get()

    if not website:
        messagebox.showwarning(title="Input Error", message="Please enter a website to search.")
        return

    try:
        with open(FILE_PATH, "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        messagebox.showerror(title="Error", message="Your database is empty.")
    else:
        if website in data:
            login = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title="Result", message=f"Login: {login} \nPassword: {password}")
        else:
            messagebox.showwarning(title="Warning", message="Website not found.")


# ---------------------------- MAIN GUI ------------------------------- #
def main():
    """Sets up the GUI and starts the Tkinter main loop."""
    global root, website_var, email_var, password_var
    global website_entry, email_entry, password_entry

    # Window setup
    root = tk.Tk()
    root.title("Password Manager")
    root.config(padx=50, pady=50)

    # Canvas with logo
    canvas = tk.Canvas(root, width=200, height=200)
    lock_img = tk.PhotoImage(file="./logo.png")
    canvas.create_image(100, 100, image=lock_img)
    canvas.grid(row=0, column=1)

    # Labels
    tk.Label(root, text="Website:").grid(row=1, column=0, sticky="w")
    tk.Label(root, text="E-mail/Username:").grid(row=2, column=0, sticky="w")
    tk.Label(root, text="Password:").grid(row=3, column=0, sticky="w")

    # Entry variables
    website_var = tk.StringVar()
    email_var = tk.StringVar()
    password_var = tk.StringVar()

    # Entries
    website_entry = tk.Entry(root, width=33, textvariable=website_var)
    website_entry.grid(row=1, column=1, columnspan=1, sticky="w")
    website_entry.focus()
    email_entry = tk.Entry(root, width=52, textvariable=email_var)
    email_entry.grid(row=2, column=1, columnspan=2, sticky="w")
    email_entry.insert(0, "name@server.com")
    password_entry = tk.Entry(root, width=33, textvariable=password_var)
    password_entry.grid(row=3, column=1, sticky="w")

    # Buttons
    tk.Button(root, text="Search", width=15, command=search).grid(row=1, column=2, sticky="w")
    tk.Button(root, text="Generate Password", width=15, command=generate).grid(row=3, column=2, sticky="w")
    tk.Button(root, text="Add", width=44, command=save).grid(row=4, column=1, columnspan=2, sticky="w")

    # Start Tkinter loop
    root.mainloop()


# ---------------------------- RUN GUI ------------------------------- #
if __name__ == "__main__":
    main()