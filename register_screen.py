from tkinter import *
from tkinter import messagebox
from backend import create_user, user_exists, email_exists, phone_exists
import subprocess
import sys
from PIL import Image, ImageTk


root = Tk()
root.title("Library Management System")
root.resizable(False, False)

# --- Change window's icon and background image ---
img = Image.open("images/library_icon.png")
ico = ImageTk.PhotoImage(img)
root.iconphoto(False, ico)

bg_image = Image.open("images/library_background.png")
bg_image = bg_image.resize((980, 600))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


# --- Cenetr content of window ---
def center_window():
    width = 980
    height = 600
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = int((screen_width - width) / 2)
    y = int((screen_height - height) / 2)
    root.geometry(f"{width}x{height}+{x}+{y}")


center_window()
frame = Frame(root)
frame.place(relx=0.5, rely=0.5, anchor=CENTER)

# --- Labels and Entry Widgets ---
font = ("Arail", 12)
main_color = "#BB5008"
option_color = "#802214"
padx = 10
pady = 5
Label(frame, text="Username", font=font).grid(row=0, column=0, padx=padx, pady=pady)
entry_username = Entry(
    frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=main_color,
    highlightcolor=option_color,
)
entry_username.grid(row=0, column=1, padx=padx, pady=pady)

Label(frame, text="Phone", font=font).grid(row=1, column=0, padx=padx, pady=pady)
entry_phone = Entry(
    frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=main_color,
    highlightcolor=option_color,
)
entry_phone.grid(row=1, column=1, padx=padx, pady=pady)

Label(frame, text="Email", font=font).grid(row=2, column=0, padx=padx, pady=pady)
entry_email = Entry(
    frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=main_color,
    highlightcolor=option_color,
)
entry_email.grid(row=2, column=1, padx=padx, pady=pady)

Label(frame, text="Password", font=font).grid(row=3, column=0, padx=padx, pady=pady)
entry_password = Entry(
    frame,
    show="*",
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=main_color,
    highlightcolor=option_color,
)
entry_password.grid(row=3, column=1, padx=padx, pady=pady)

# show password
show_var = BooleanVar(value=False)


def toggle_password():
    if show_var.get():
        entry_password.config(show="")  # Show text
    else:
        entry_password.config(show="*")  # Hide text


show_check = Checkbutton(
    frame,
    text="Show Password",
    variable=show_var,
    command=toggle_password,
    font=("Arial", 10, "bold"),
    activebackground=option_color,
    selectcolor=main_color,
    relief="flat",
    cursor="hand2",
)
show_check.grid(row=3, column=2, sticky="w", pady=(0, 10))

Label(frame, text="Security Question", font=font).grid(
    row=4, column=0, padx=padx, pady=pady
)
Label(frame, text="What's your favourite color").grid(
    row=5, column=0, padx=padx, pady=pady
)
entry_security = Entry(
    frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=main_color,
    highlightcolor=option_color,
)
entry_security.grid(row=5, column=1, padx=padx, pady=pady)


# --- Submit Function ---
def register():
    username = entry_username.get()
    phone = entry_phone.get()
    email = entry_email.get()
    password = entry_password.get()
    question = entry_security.get()

    if not all([username, phone, email, password, question]):
        messagebox.showerror("Error", "Please fill in all fields")
        return

    if user_exists(username):
        messagebox.showerror("Error", "Username already exists")
        return
    if email_exists(email):
        messagebox.showerror("Error", "Email already registered")
        return
    if phone_exists(phone):
        messagebox.showerror("Error", "Phone already registered")
        return

    result = create_user(username, phone, email, password, question)
    if result == True:
        messagebox.showinfo("Success", "User registered successfully")
        root.destroy()
        subprocess.run(["python", "login_screen.py"])
    else:
        messagebox.showerror("Error", result)


def back_to_login():
    root.destroy()
    subprocess.run(["python", "login_screen.py"])
    import login_screen  # Assuming login_screen.py contains the login functionality

    # subprocess.run([sys.executable, "login_screen.py"])


# --- Control Button ---
Button(
    frame,
    text="📝Register",
    command=register,
    bg=main_color,
    font="Arial",
    activebackground=option_color,
    relief="flat",
    cursor="hand2",
).grid(row=6, column=0, columnspan=2, pady=20)
Button(
    frame,
    text="🔙",
    command=back_to_login,
    font="Arial",
    activebackground=option_color,
    relief="flat",
    cursor="hand2",
).grid(row=7, column=0, columnspan=2, pady=20)

root.mainloop()
