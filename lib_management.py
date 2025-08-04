from tkinter import *
from tkinter import ttk, messagebox
from backend import *
from PIL import Image, ImageTk

# ----------- Create Main Window -----------
frame = Tk()
frame.resizable(False, False)
frame.title("Library Management System")

MAIN_COLOR = "#BB5008"
OPTION_COLOR = "#802214"
font = ("Arial", 10)


def center_window():
    width = 980
    height = 600
    screen_width = frame.winfo_screenwidth()
    screen_height = frame.winfo_screenheight()
    x = int((screen_width - width) / 2)
    y = int((screen_height - height) / 2)
    frame.geometry(f"{width}x{height}+{x}+{y}")


center_window()

# ----------- Set App Icon -----------
img = Image.open("images/library_icon.png")
ico = ImageTk.PhotoImage(img)
frame.iconphoto(False, ico)

# ----------- Left Frame (Inputs + Buttons) -----------
left_frame = Frame(frame)
left_frame.grid(row=0, column=0, sticky="n", padx=10, pady=10)

Label(left_frame, text="Book Title:", font=font).grid(
    row=0, column=0, sticky="e", pady=5
)
Label(left_frame, text="Book Author:", font=font).grid(
    row=1, column=0, sticky="e", pady=5
)
Label(left_frame, text="Publish Year:", font=font).grid(
    row=2, column=0, sticky="e", pady=5
)
Label(left_frame, text="Category:", font=font).grid(row=3, column=0, sticky="e", pady=5)

txt_title = Entry(
    left_frame,
    width=30,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=MAIN_COLOR,
    highlightcolor=OPTION_COLOR,
)
txt_author = Entry(
    left_frame,
    width=30,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=MAIN_COLOR,
    highlightcolor=OPTION_COLOR,
)
txt_year = Entry(
    left_frame,
    width=30,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=MAIN_COLOR,
    highlightcolor=OPTION_COLOR,
)
txt_category = Entry(
    left_frame,
    width=30,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=MAIN_COLOR,
    highlightcolor=OPTION_COLOR,
)


txt_title.grid(row=0, column=1, pady=5)
txt_author.grid(row=1, column=1, pady=5)
txt_year.grid(row=2, column=1, pady=5)
txt_category.grid(row=3, column=1, pady=5)


# ---------- buttons Functions ----------
def clear_fields():
    txt_title.delete(0, END)
    txt_author.delete(0, END)
    txt_year.delete(0, END)
    txt_category.delete(0, END)


def add():
    title = txt_title.get().strip()
    author = txt_author.get().strip()
    year = txt_year.get().strip()
    category = txt_category.get().strip()
    if not (title and author and year and category):
        messagebox.showwarning("Missing Info", "All fields must be filled")
        return
    book_id = add_book(title, author, year, category)
    tree.insert("", END, values=(book_id, title, author, year, category))
    clear_fields()


def remove():
    select = tree.selection()
    for book in select:
        id = tree.item(book)["values"][0]
        tree.delete(book)
        delete_book(id)


def update():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Warning", "Please select one book")
        return
    id = get_bookID_by_title(tree.item(selected)["values"][1])
    title = txt_title.get().strip()
    author = txt_author.get().strip()
    year = txt_year.get().strip()
    category = txt_category.get().strip()
    update_book(id, title, author, year, category)
    tree.item(selected, values=(id, title, author, year, category))
    clear_fields()


def view():
    for book in tree.get_children():
        tree.delete(book)
    insert_database_in_table()
    clear_fields()


def search_table():
    query = search_entry.get().strip()
    if not query:
        messagebox.showwarning("Warning", "Please enter a book name")
        return
    for item in tree.get_children():
        tree.delete(item)
    results = search_books_by_title_or_id_or_author(query)
    for book in results:
        tree.insert("", END, values=book)
    search_entry.delete(0, END)


def back_to_dashboard_mangement():
    frame.destroy()
    import admin_dashboard


# ----------- Buttons (Two per row) -----------
button_frame = Frame(left_frame)
button_frame.grid(row=4, column=0, columnspan=2, pady=15)

Button(
    button_frame,
    text="➕Add",
    command=add,
    width=20,
    bg=MAIN_COLOR,
    font=font,
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).grid(row=0, column=0, padx=5, pady=5)
Button(
    button_frame,
    text="❌Remove",
    command=remove,
    width=20,
    bg=MAIN_COLOR,
    font=font,
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).grid(row=0, column=1, padx=5, pady=5)
Button(
    button_frame,
    text="♻️Update",
    command=update,
    width=20,
    bg=MAIN_COLOR,
    font=font,
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).grid(row=1, column=0, padx=5, pady=5)
Button(
    button_frame,
    text="📚View All",
    command=view,
    width=20,
    bg=MAIN_COLOR,
    font=font,
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).grid(row=1, column=1, padx=5, pady=5)
Button(
    button_frame,
    text="🔃Clear",
    command=clear_fields,
    width=20,
    bg=MAIN_COLOR,
    font=font,
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).grid(row=2, column=1, padx=5, pady=5)
Button(
    button_frame,
    text="🔙",
    command=lambda: back_to_dashboard_mangement(),
    width=12,
    font="Arial",
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).grid(row=2, column=0, padx=5, pady=5)

# ----------- Right Frame (Search + Table) -----------
right_frame = Frame(frame)
right_frame.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

# -- Search bar
search_frame = Frame(right_frame)
search_frame.pack(fill=X, pady=(0, 10))

search_entry = Entry(
    search_frame,
    width=40,
    bd=1,
    relief="flat",
    highlightthickness=1,
    highlightbackground=MAIN_COLOR,
    highlightcolor=OPTION_COLOR,
)
search_entry.pack(side=LEFT, padx=(0, 5))

Button(
    search_frame,
    text="🔍",
    command=search_table,
    font=("Arial", 20),
    activebackground=OPTION_COLOR,
    relief="flat",
    cursor="hand2",
).pack(side=LEFT)

# -- Treeview inside a grid frame
tree_frame = Frame(right_frame)
tree_frame.pack(fill=BOTH, expand=True)

columns = ["book_id", "title", "author", "publish_year", "category"]
tree = ttk.Treeview(
    tree_frame, columns=columns, show="headings", selectmode="browse", height=19
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(
        col,
        anchor=CENTER,
        width=115,
    )

# Treeview Scrollbar
scrollbar = ttk.Scrollbar(tree_frame, orient=VERTICAL, command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.grid(row=0, column=0, sticky="nsew")
scrollbar.grid(row=0, column=1, sticky="ns")

tree_frame.grid_rowconfigure(0, weight=1)
tree_frame.grid_columnconfigure(0, weight=1)

# ----------- Treeview Style -----------
style = ttk.Style()
style.theme_use("clam")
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


def insert_database_in_table():
    all_books = get_all_books()
    for book in all_books:
        tree.insert("", END, values=book)


def fill():
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    if values:
        clear_fields()
        txt_title.insert(0, values[1])
        txt_author.insert(0, values[2])
        txt_year.insert(0, values[3])
        txt_category.insert(0, values[4])


tree.bind("<ButtonRelease-1>", lambda event: fill())

# Load data initially
insert_database_in_table()

frame.mainloop()
