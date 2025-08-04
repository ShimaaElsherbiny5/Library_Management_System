import tkinter as tk
from tkinter import ttk, messagebox
from backend import get_books_with_status, get_statistics, get_current_borrowed_books
import subprocess
import sys
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Library Management System")
root.resizable(False, False)

# --- Change window's icon ---
img = Image.open("images/library_icon.png")
ico = ImageTk.PhotoImage(img)
root.iconphoto(False, ico)

# ---------- Themes ----------
MAIN_COLOR = "#BB5008"
OPTION_COLOR = "#802214"
font = ("Arail", 12)
padx = 10
pady = 5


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

# ---------- Screen division ----------
main_frame = tk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=True)

left_frame = tk.Frame(main_frame, width=150)
left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

right_frame = tk.Frame(main_frame)
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

# ---------- Search ----------
top_frame = tk.Frame(right_frame)
top_frame.pack(fill=tk.X, pady=(0, 10))

search_entry = tk.Entry(
    top_frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=MAIN_COLOR,
    highlightcolor=OPTION_COLOR,
)
search_entry.pack(side=tk.LEFT, padx=(0, 10))


def search_book():
    query = search_entry.get()
    all_books = get_books_with_status()
    filtered = [book for book in all_books if query in book[1].lower()]
    update_table(filtered)
    search_entry.delete(0, tk.END)


tk.Button(
    top_frame,
    text="🔍",
    command=search_book,
    font=("Arial", 20),
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).pack(side=tk.LEFT)

# ---------- Static table ----------

columns = ("Title", "Status", "Borrowed Name", "Borrow Date", "Due Date")
tree = ttk.Treeview(right_frame, columns=columns, show="headings", selectmode="browse")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=tk.CENTER, width=130)

style = ttk.Style()
style.theme_use("default")

style.configure(
    "Treeview.Heading",
    font=("Arial", 11, "bold"),
    foreground="black",
    background=MAIN_COLOR,
)

style.configure("Treeview", font=("Arial", 11), rowheight=25)

style.map(
    "Treeview",
    background=[("selected", OPTION_COLOR)],
    foreground=[("selected", "white")],
)


scrollbar = ttk.Scrollbar(right_frame, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)


# ---------- Functions ----------
def update_table(data):
    tree.delete(*tree.get_children())
    for row in data:
        title = row[1]
        status = row[5]
        borrowed_info = get_current_borrowed_books()
        match = next((x for x in borrowed_info if x[1] == title), None)
        if match:
            name, _, borrow_date, due_date = match
        else:
            name = borrow_date = due_date = "-"
        tree.insert("", "end", values=(title, status, name, borrow_date, due_date))


def view_books():
    books = get_books_with_status()
    update_table(books)


view_books()


def on_report():
    stats = get_statistics()
    message = (
        f"📚 Number of books: {stats['total_books']}\n"
        f"👤 Number of users: {stats['users']}\n"
        f"🔁 Borrowed books: {stats['borrowed']}\n"
        f"✅ Available books: {stats['available']}\n"
        f"⚠️ Overdue: {stats['overdue']}"
    )
    messagebox.showinfo("Report", message)


def back_to_admin_dashboard():
    root.destroy()
    # import admin_dashboard  # Assuming admin_dashboard.py contains the admin dashboard functionality
    subprocess.run(["python", "admin_dashboard.py"])


# ---------- Control Buttons ----------

frame = tk.Frame(left_frame)
frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

tk.Button(
    frame,
    text="📚View All",
    width=12,
    command=view_books,
    bg=MAIN_COLOR,
    font="Arial",
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).pack(pady=10)
tk.Button(
    frame,
    text="📊 Report",
    width=12,
    command=on_report,
    bg=MAIN_COLOR,
    font="Arial",
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).pack(pady=10)
tk.Button(
    frame,
    text="🔙",
    width=12,
    command=back_to_admin_dashboard,
    font="Arial",
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).pack(pady=10)


root.mainloop()
