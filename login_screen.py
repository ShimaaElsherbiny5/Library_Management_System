from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import subprocess
import sys
from backend import verify_login, get_user_id

root = Tk()
root.title("Library Management System")
root.resizable(False, False)

# --- Set Window Icon & Background ---
img = Image.open("images/library_icon.png")
ico = ImageTk.PhotoImage(img)
root.iconphoto(False, ico)

bg_image = Image.open("images/library_background.png")
bg_image = bg_image.resize((980, 600))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


# --- Center the Window ---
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

# --- Styling ---
font = ("Arial", 12)
main_color = "#BB5008"
option_color = "#802214"
padx = 10
pady = 10

# --- Labels & Entries ---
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

Label(frame, text="Password", font=font).grid(row=1, column=0, padx=padx, pady=pady)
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
entry_password.grid(row=1, column=1, padx=padx, pady=pady)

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
show_check.grid(row=1, column=2, sticky="w", pady=(0, 10))


# --- Login Function ---
def login():
    username = entry_username.get()
    password = entry_password.get()

    if not username or not password:
        messagebox.showerror("Error", "Please enter both username and password")
        return

    role = verify_login(username, password)
    if role:
        messagebox.showinfo("Success", f"Welcome {username} ({role})")

        user_id = get_user_id(username)

        root.destroy()

        # You can change these paths depending on how you organize the project
        if role == "admin":
            subprocess.run([sys.executable, "admin_dashboard.py", str(user_id)])
        else:
            subprocess.run([sys.executable, "user_dashboard.py", username])
    else:
        messagebox.showerror("Error", "Invalid username or password")


def open_forget_password_screen():
    root.destroy()
    # import forget_screen
    subprocess.run(["python", "forget_screen.py"])


# --- Buttons ---
Button(
    frame,
    text="🔐 Login",
    command=login,
    bg=main_color,
    font="Arial",
    activebackground=option_color,
    relief="flat",
    cursor="hand2",
).grid(row=2, column=0, columnspan=2, pady=20)

Button(
    frame,
    text="📝 Register",
    command=lambda: [root.destroy(), subprocess.run(["python", "register_screen.py"])],
    bg=main_color,
    font="Arial",
    activebackground=option_color,
    relief="flat",
    cursor="hand2",
).grid(row=3, column=0, columnspan=2)

forget_button = Button(
    frame,
    text="Forgot Password?",
    fg=option_color,
    bd=0,
    font=("Arial", 10, "underline"),
    cursor="hand2",
    command=open_forget_password_screen,
)
forget_button.grid(row=4, column=0, columnspan=2, pady=(10, 0))


root.mainloop()
