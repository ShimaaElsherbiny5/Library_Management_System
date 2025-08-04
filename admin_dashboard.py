import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from backend import *

# ----------- Window Setup ------------
root = tk.Tk()
w, h = 980, 600
x = (root.winfo_screenwidth() - w) // 2
y = (root.winfo_screenheight() - h) // 2
root.geometry(f"{w}x{h}+{x}+{y}")
root.resizable(False, False)
root.title("Admin Dashboard")

# ----------- Icon & Background ------------
icon = ImageTk.PhotoImage(Image.open("images/library_icon.png"))
root.iconphoto(False, icon)

bg_image = Image.open("images/library_background.png").resize((w, h))
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ----------- Button Area Frame ------------
button_frame = tk.Frame(root, bg="#ffffff", bd=0, highlightthickness=0)
button_frame.place(relx=0.5, rely=0.5, anchor="center", width=500, height=300)

# ----------- Load Button Images ------------
statistics_img = Image.open("images/statistics.png").resize((100, 100))
statistics_photo = ImageTk.PhotoImage(statistics_img)

management_img = Image.open("images/management.png").resize((100, 100))
management_photo = ImageTk.PhotoImage(management_img)


# ----------- Actions ------------
def open_statistics():
    root.destroy()
    import lib_static


def open_management():
    root.destroy()
    import lib_management


# ----------- Hover Effects ------------
def on_enter(e):
    e.widget.config(bg="#f5f5f5")


def on_leave(e):
    e.widget.config(bg="white")


# ----------- Create Icon Button + Label Pair ------------
def create_icon_button(parent, image, text, command):
    frame = tk.Frame(parent, bg="white")
    btn = tk.Button(
        frame,
        image=image,
        command=command,
        bd=0,
        bg="white",
        activebackground="white",
        cursor="hand2",
    )
    btn.pack()
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    label = tk.Label(frame, text=text, font=("Segoe UI", 12), bg="white")
    label.pack(pady=8)
    return frame


# ----------- Layout ------------
tk.Label(
    button_frame,
    text="Welcome to Dashboard",
    font=("Segoe UI", 18, "bold"),
    bg="#ffffff",
).pack(pady=(20, 10))

button_row = tk.Frame(button_frame, bg="#ffffff")
button_row.pack(pady=10)

btn_stat = create_icon_button(
    button_row, statistics_photo, "Statistics", open_statistics
)
btn_stat.pack(side=tk.LEFT, padx=50)

btn_mgmt = create_icon_button(
    button_row, management_photo, "Management", open_management
)
btn_mgmt.pack(side=tk.LEFT, padx=50)

root.mainloop()
