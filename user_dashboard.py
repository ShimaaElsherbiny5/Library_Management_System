import tkinter as tk
from tkinter import ttk, messagebox
import backend
from PIL import Image, ImageTk
import sys

CURRENT_USERNAME = sys.argv[1]
USER_ID = backend.get_user_id(CURRENT_USERNAME)

# CURRENT_USERNAME = "shimaa"
# USER_ID = backend.get_user_id(CURRENT_USERNAME)

root = tk.Tk()
root.title("Library System")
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

title_label = tk.Label(
    root, text="Hi" + " " + CURRENT_USERNAME, font=("Arial", 16, "bold"), fg=MAIN_COLOR
)
title_label.pack(pady=10)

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
    results = backend.search_books_by_title_or_id_or_author(query)
    update_table(results)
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

# ---------- Books Table ----------
columns = ("ID", "Title", "Author", "Year", "Category", "Status")
tree = ttk.Treeview(right_frame, columns=columns, show="headings", selectmode="browse")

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


for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=tk.CENTER, width=130)

scrollbar = ttk.Scrollbar(right_frame, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)


# ---------- Functions ----------
def update_table(data):
    tree.delete(*tree.get_children())
    for book in data:
        tree.insert("", tk.END, values=book)


def view_books():
    books = backend.get_books_with_status()
    update_table(books)


def borrow_selected_book():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Error", "Please select a book to borrow.")
        return
    item = tree.item(selected[0])["values"]
    book_id, title, status = item[0], item[1], item[-1]
    if status == "Borrowed":
        messagebox.showinfo("Info", f"'{title}' is already borrowed.")
        return
    backend.borrow_book(USER_ID, book_id)
    messagebox.showinfo("Success", f"You borrowed '{title}'.")
    view_books()


def return_selected_book():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Error", "Please select a book to return.")
        return
    item = tree.item(selected[0])["values"]
    book_id, title, status = item[0], item[1], item[-1]
    if status == "Available":
        messagebox.showinfo("Info", f"'{title}' is already available.")
        return
    backend.return_book(USER_ID, book_id)
    messagebox.showinfo("Success", f"You returned '{title}'.")
    view_books()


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
    text="📥Borrow",
    width=12,
    command=borrow_selected_book,
    bg=MAIN_COLOR,
    font="Arial",
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).pack(pady=10)
tk.Button(
    frame,
    text="📤Return",
    width=12,
    command=return_selected_book,
    bg=MAIN_COLOR,
    font="Arial",
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).pack(pady=10)

view_books()

root.mainloop()
