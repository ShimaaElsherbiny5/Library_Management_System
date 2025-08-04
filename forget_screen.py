import tkinter as tk
from tkinter import messagebox
from backend import get_password_by_security
import subprocess
from PIL import Image, ImageTk

# Main window
root = tk.Tk()
root.title("Library Management System")
root.resizable(False, False)

# --- Change window's icon ---
img = Image.open("images/library_icon.png")
ico = ImageTk.PhotoImage(img)
root.iconphoto(False, ico)

bg_image = Image.open("images/library_background.png")
bg_image = bg_image.resize((980, 600))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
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
frame = tk.Frame(root)
frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)


# --- Button Function ---
def submit_action():
    username = username_entry.get().strip()
    answer = security_answer_entry.get().strip()

    if not username or not answer:
        messagebox.showwarning("Missing Info", "Please fill in all fields.")
        return

    password = get_password_by_security(username, answer)
    if password:
        messagebox.showinfo("Password Found", f"Your password is: {password}")
        root.destroy()
        subprocess.run(["python", "login_screen.py"])
    else:
        messagebox.showerror("Error", "Incorrect username or security answer.")


# --- Labels and Entry Widgets ---
font = ("Arail", 12)
main_color = "#BB5008"
option_color = "#802214"
padx = 10
pady = 5
username_label = tk.Label(frame, text="Username:", font=font)
username_label.grid(row=0, column=0, padx=padx, pady=pady)

username_entry = tk.Entry(
    frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=main_color,
    highlightcolor=option_color,
)
username_entry.grid(row=0, column=1, padx=padx, pady=pady)

security_label = tk.Label(frame, text="Security Question", font=font)
security_label.grid(row=1, column=0, padx=padx, pady=pady)

security_question_label = tk.Label(
    frame, text="What is your favorite color?", font=font
)
security_question_label.grid(row=2, column=0, padx=padx, pady=pady)

security_answer_entry = tk.Entry(
    frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=main_color,
    highlightcolor=option_color,
)
security_answer_entry.grid(row=2, column=1, padx=padx, pady=pady)

# Submit Button
submit_button = tk.Button(
    frame,
    text="📝Submit",
    command=submit_action,
    bg=main_color,
    font="Arial",
    activebackground=option_color,
    relief="flat",
    cursor="hand2",
)
submit_button.grid(row=3, column=0, columnspan=2, pady=20)

root.mainloop()
