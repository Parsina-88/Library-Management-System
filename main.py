import tkinter as tk
from tkinter import ttk, messagebox

import database
from dialogs import BookDialog, LoanDialog


# ==========================================
# COLORS
# ==========================================

BG = "#17191D"
PANEL = "#22252B"
FIELD = "#2D3138"

WHITE = "#F5F5F5"
MUTED = "#A0A5AE"
BORDER = "#3B4049"

BUTTON = "#3A3F48"
BUTTON_HOVER = "#505660"

GREEN = "#3D8B68"
GREEN_HOVER = "#4BA47D"

ORANGE = "#A8783E"
ORANGE_HOVER = "#C08C4C"

RED = "#A94B4B"
RED_HOVER = "#C35B5B"

BLUE = "#596B83"
BLUE_HOVER = "#71839C"

PURPLE = "#76648E"
PURPLE_HOVER = "#8B77A6"

TEAL = "#477F80"
TEAL_HOVER = "#579697"


# ==========================================
# ROUNDED BUTTON
# ==========================================

class RoundedButton(tk.Canvas):

    def __init__(
        self,
        parent,
        text,
        command,
        bg_color=BUTTON,
        hover_color=BUTTON_HOVER,
        width=115,
        height=42
    ):

        super().__init__(
            parent,
            width=width,
            height=height,
            bg=parent.cget("bg"),
            highlightthickness=0,
            bd=0,
            cursor="hand2"
        )

        self.command = command
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text = text
        self.width = width
        self.height = height

        self.draw_button(self.bg_color)

        self.bind(
            "<Enter>",
            lambda event: self.draw_button(self.hover_color)
        )

        self.bind(
            "<Leave>",
            lambda event: self.draw_button(self.bg_color)
        )

        self.bind(
            "<Button-1>",
            self.on_click
        )

    def draw_button(self, color):

        self.delete("all")

        radius = 11

        points = [
            2 + radius, 2,
            self.width - 2 - radius, 2,
            self.width - 2, 2,
            self.width - 2, 2 + radius,
            self.width - 2, self.height - 2 - radius,
            self.width - 2, self.height - 2,
            self.width - 2 - radius, self.height - 2,
            2 + radius, self.height - 2,
            2, self.height - 2,
            2, self.height - 2 - radius,
            2, 2 + radius,
            2, 2
        ]

        self.create_polygon(
            points,
            smooth=True,
            fill=color,
            outline=""
        )

        self.create_text(
            self.width // 2,
            self.height // 2,
            text=self.text,
            fill=WHITE,
            font=("Segoe UI", 9, "bold")
        )

    def on_click(self, event):

        if self.command:
            self.command()


# ==========================================
# MAIN APPLICATION
# ==========================================

class LibraryApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Parsina Library Management System"
        )

        self.root.geometry("1250x760")
        self.root.minsize(1050, 650)

        self.root.configure(bg=BG)

        self.selected_book_id = None

        self.setup_style()

        self.create_header()
        self.create_dashboard()
        self.create_toolbar()
        self.create_table()
        self.create_statusbar()

        self.refresh_all()

    # ==========================================
    # TABLE STYLE
    # ==========================================

    def setup_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=PANEL,
            foreground=WHITE,
            fieldbackground=PANEL,
            rowheight=43,
            font=("Segoe UI", 10),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#30343C",
            foreground=WHITE,
            font=("Segoe UI", 10, "bold"),
            padding=12,
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#4B5665")
            ],
            foreground=[
                ("selected", WHITE)
            ]
        )

        style.map(
            "Treeview.Heading",
            background=[
                ("active", "#414751")
            ]
        )

        style.configure(
            "Vertical.TScrollbar",
            background="#414751",
            troughcolor=BG,
            bordercolor=BG,
            arrowcolor=WHITE
        )

    # ==========================================
    # HEADER
    # ==========================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg=PANEL,
            height=85
        )

        header.pack(
            fill="x",
            pady=(0, 5)
        )

        header.pack_propagate(False)

        tk.Label(
            header,
            text="▤",
            font=("Segoe UI Symbol", 28, "bold"),
            bg=PANEL,
            fg="#D0D3D9"
        ).pack(
            side="left",
            padx=(28, 12)
        )

        tk.Label(
            header,
            text="Library Management System",
            font=("Segoe UI", 19, "bold"),
            bg=PANEL,
            fg=WHITE
        ).pack(
            side="left"
        )

        tk.Label(
            header,
            text="PARSINA LIBRARY  ●",
            font=("Segoe UI", 10, "bold"),
            bg=PANEL,
            fg="#AEB5BF"
        ).pack(
            side="right",
            padx=30
        )

    # ==========================================
    # DASHBOARD
    # ==========================================

    def create_dashboard(self):

        container = tk.Frame(
            self.root,
            bg=BG
        )

        container.pack(
            fill="x",
            padx=22,
            pady=(20, 15)
        )

        self.stat_labels = []

        cards = [
            ("▤", "Total Books", WHITE),
            ("✓", "Available", "#72B994"),
            ("↗", "Borrowed", "#D5AA70"),
            ("↩", "Returned", "#A998C5")
        ]

        for icon, title, color in cards:

            card = tk.Frame(
                container,
                bg=PANEL,
                height=120,
                highlightbackground=BORDER,
                highlightthickness=1
            )

            card.pack(
                side="left",
                expand=True,
                fill="both",
                padx=7
            )

            card.pack_propagate(False)

            tk.Label(
                card,
                text=icon,
                font=("Segoe UI Symbol", 21, "bold"),
                bg=PANEL,
                fg=color
            ).pack(
                pady=(12, 0)
            )

            tk.Label(
                card,
                text=title,
                font=("Segoe UI", 10),
                bg=PANEL,
                fg=MUTED
            ).pack(
                pady=(2, 0)
            )

            number = tk.Label(
                card,
                text="0",
                font=("Segoe UI", 23, "bold"),
                bg=PANEL,
                fg=color
            )

            number.pack()

            self.stat_labels.append(number)

    # ==========================================
    # TOOLBAR
    # ==========================================

    def create_toolbar(self):

        toolbar = tk.Frame(
            self.root,
            bg=BG
        )

        toolbar.pack(
            fill="x",
            padx=22,
            pady=12
        )

        self.search_entry = tk.Entry(
            toolbar,
            font=("Segoe UI", 10),
            bg=FIELD,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=0,
            width=19,
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor="#777E89"
        )

        self.search_entry.pack(
            side="left",
            ipady=10,
            padx=(0, 5)
        )

        self.search_entry.insert(
            0,
            "Search books..."
        )

        self.search_entry.bind(
            "<FocusIn>",
            self.clear_search_placeholder
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_books()
        )

        self.add_button(
            toolbar,
            "⌕  Search",
            self.search_books,
            BLUE,
            BLUE_HOVER,
            88
        )

        self.add_button(
            toolbar,
            "↻  Refresh",
            self.refresh_all,
            BUTTON,
            BUTTON_HOVER,
            92
        )

        self.add_button(
            toolbar,
            "＋  Add Book",
            self.add_book,
            GREEN,
            GREEN_HOVER,
            105
        )

        self.add_button(
            toolbar,
            "✎  Edit",
            self.edit_book,
            PURPLE,
            PURPLE_HOVER,
            75
        )

        self.add_button(
            toolbar,
            "▤  Delete",
            self.delete_book,
            RED,
            RED_HOVER,
            85
        )

        self.add_button(
            toolbar,
            "↗  Borrow",
            self.borrow_book,
            ORANGE,
            ORANGE_HOVER,
            90
        )

        self.add_button(
            toolbar,
            "↩  Return",
            self.return_book,
            TEAL,
            TEAL_HOVER,
            88
        )

        self.add_button(
            toolbar,
            "☷  History",
            self.show_history,
            BUTTON,
            BUTTON_HOVER,
            90
        )

    def add_button(
        self,
        parent,
        text,
        command,
        color,
        hover,
        width
    ):

        RoundedButton(
            parent,
            text,
            command,
            bg_color=color,
            hover_color=hover,
            width=width,
            height=42
        ).pack(
            side="left",
            padx=3
        )

    def clear_search_placeholder(self, event):

        if self.search_entry.get() == "Search books...":

            self.search_entry.delete(
                0,
                tk.END
            )

    # ==========================================
    # BOOK TABLE
    # ==========================================

    def create_table(self):

        container = tk.Frame(
            self.root,
            bg=BG
        )

        container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        tk.Label(
            container,
            text="BOOK COLLECTION",
            font=("Segoe UI", 14, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(
            anchor="w",
            pady=(5, 12)
        )

        table_frame = tk.Frame(
            container,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        table_frame.pack(
            fill="both",
            expand=True
        )

        columns = (
            "id",
            "code",
            "title",
            "author",
            "status"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        self.tree.heading(
            "id",
            text="ID"
        )

        self.tree.heading(
            "code",
            text="BOOK CODE"
        )

        self.tree.heading(
            "title",
            text="BOOK TITLE"
        )

        self.tree.heading(
            "author",
            text="AUTHOR"
        )

        self.tree.heading(
            "status",
            text="STATUS"
        )

        self.tree.column(
            "id",
            width=60,
            anchor="center"
        )

        self.tree.column(
            "code",
            width=140,
            anchor="center"
        )

        self.tree.column(
            "title",
            width=320
        )

        self.tree.column(
            "author",
            width=250
        )

        self.tree.column(
            "status",
            width=140,
            anchor="center"
        )

        self.tree.tag_configure(
            "even",
            background=PANEL,
            foreground=WHITE
        )

        self.tree.tag_configure(
            "odd",
            background="#292D34",
            foreground=WHITE
        )

        self.tree.tag_configure(
            "available",
            foreground="#83C9A2"
        )

        self.tree.tag_configure(
            "borrowed",
            foreground="#D9B17B"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview,
            style="Vertical.TScrollbar"
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.on_select
        )

        self.tree.bind(
            "<Double-1>",
            lambda event: self.edit_book()
        )

    # ==========================================
    # STATUS BAR
    # ==========================================

    def create_statusbar(self):

        self.status_label = tk.Label(
            self.root,
            text="PARSINA LIBRARY  |  READY",
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 9),
            anchor="w",
            padx=22,
            pady=11
        )

        self.status_label.pack(
            fill="x",
            side="bottom"
        )

    # ==========================================
    # SELECT BOOK
    # ==========================================

    def on_select(self, event):

        selected = self.tree.selection()

        if selected:

            values = self.tree.item(
                selected[0],
                "values"
            )

            self.selected_book_id = int(
                values[0]
            )

        else:

            self.selected_book_id = None

    def get_selected_book(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a book first.",
                parent=self.root
            )

            return None

        values = self.tree.item(
            selected[0],
            "values"
        )

        return int(values[0])

    # ==========================================
    # REFRESH
    # ==========================================

    def refresh_books(self, search=""):

        for item in self.tree.get_children():

            self.tree.delete(item)

        books = database.get_books(search)

        for index, book in enumerate(books):

            status = str(book[4]).lower()

            tags = [
                "even" if index % 2 == 0 else "odd"
            ]

            if status == "available":
                tags.append("available")

            elif status == "borrowed":
                tags.append("borrowed")

            self.tree.insert(
                "",
                "end",
                values=book,
                tags=tuple(tags)
            )

        self.status_label.config(
            text=f"PARSINA LIBRARY  |  SHOWING {len(books)} BOOK(S)"
        )

    def refresh_statistics(self):

        stats = database.get_statistics()

        for label, number in zip(
            self.stat_labels,
            stats
        ):

            label.config(
                text=str(number)
            )

    def refresh_all(self):

        search = self.search_entry.get().strip()

        if search == "Search books...":
            search = ""

        self.refresh_books(search)
        self.refresh_statistics()

    # ==========================================
    # SEARCH
    # ==========================================

    def search_books(self):

        search = self.search_entry.get().strip()

        if search == "Search books...":
            search = ""

        self.refresh_books(search)

    # ==========================================
    # ADD BOOK
    # ==========================================

    def add_book(self):

        BookDialog(
            self.root,
            "Add New Book",
            self.save_new_book
        )

    def save_new_book(self, code, title, author):

        try:

            database.add_book(
                code,
                title,
                author
            )

            messagebox.showinfo(
                "Success",
                "Book added successfully.",
                parent=self.root
            )

            self.refresh_all()

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not add book:\n{error}",
                parent=self.root
            )

    # ==========================================
    # EDIT BOOK
    # ==========================================

    def edit_book(self):

        book_id = self.get_selected_book()

        if book_id is None:
            return

        book = database.get_book(book_id)

        if not book:
            return

        loan = database.get_loan(book_id)

        if loan:

            messagebox.showwarning(
                "Book Borrowed",
                "Return this book before editing it.",
                parent=self.root
            )

            return

        BookDialog(
            self.root,
            "Edit Book",
            lambda code, title, author:
                self.save_edited_book(
                    book_id,
                    code,
                    title,
                    author
                ),
            book
        )

    def save_edited_book(
        self,
        book_id,
        code,
        title,
        author
    ):

        try:

            database.update_book(
                book_id,
                code,
                title,
                author
            )

            messagebox.showinfo(
                "Success",
                "Book updated successfully.",
                parent=self.root
            )

            self.refresh_all()

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not update book:\n{error}",
                parent=self.root
            )

    # ==========================================
    # DELETE BOOK
    # ==========================================

    def delete_book(self):

        book_id = self.get_selected_book()

        if book_id is None:
            return

        loan = database.get_loan(book_id)

        if loan:

            messagebox.showwarning(
                "Book Borrowed",
                "Return the book before deleting it.",
                parent=self.root
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this book?\n\n"
            "Books with borrowing history cannot be deleted.",
            parent=self.root
        )

        if not confirm:
            return

        try:

            database.delete_book(book_id)

            messagebox.showinfo(
                "Success",
                "Book deleted successfully.",
                parent=self.root
            )

            self.refresh_all()

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not delete book:\n{error}",
                parent=self.root
            )

    # ==========================================
    # BORROW BOOK
    # ==========================================

    def borrow_book(self):

        book_id = self.get_selected_book()

        if book_id is None:
            return

        loan = database.get_loan(book_id)

        if loan:

            messagebox.showwarning(
                "Unavailable",
                "This book is already borrowed.",
                parent=self.root
            )

            return

        LoanDialog(
            self.root,
            book_id,
            self.save_loan
        )

    def save_loan(
        self,
        book_id,
        borrower,
        loan_date,
        due_date
    ):

        try:

            database.borrow_book(
                book_id,
                borrower,
                loan_date,
                due_date
            )

            messagebox.showinfo(
                "Success",
                "Book borrowed successfully.",
                parent=self.root
            )

            self.refresh_all()

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not borrow book:\n{error}",
                parent=self.root
            )

    # ==========================================
    # RETURN BOOK
    # ==========================================

    def return_book(self):

        book_id = self.get_selected_book()

        if book_id is None:
            return

        loan = database.get_loan(book_id)

        if not loan:

            messagebox.showwarning(
                "Not Borrowed",
                "This book is not currently borrowed.",
                parent=self.root
            )

            return

        confirm = messagebox.askyesno(
            "Return Book",
            f"Borrower: {loan[0]}\n"
            f"Loan Date: {loan[1]}\n"
            f"Due Date: {loan[2]}\n\n"
            "Confirm book return?",
            parent=self.root
        )

        if not confirm:
            return

        try:

            database.return_book(book_id)

            messagebox.showinfo(
                "Success",
                "Book returned successfully.",
                parent=self.root
            )

            self.refresh_all()

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error),
                parent=self.root
            )

    # ==========================================
    # BORROWING HISTORY
    # ==========================================

    def show_history(self):

        history = database.get_loan_history()

        window = tk.Toplevel(self.root)

        window.title("Borrowing History")
        window.geometry("950x480")
        window.minsize(750, 350)
        window.configure(bg=BG)

        header = tk.Frame(
            window,
            bg=PANEL,
            height=75
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="☷  BOOK BORROWING HISTORY",
            font=("Segoe UI", 16, "bold"),
            bg=PANEL,
            fg=WHITE
        ).pack(
            side="left",
            padx=25,
            pady=18
        )

        table_frame = tk.Frame(
            window,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        columns = (
            "code",
            "title",
            "borrower",
            "loan_date",
            "due_date",
            "return_date"
        )

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "code": "BOOK CODE",
            "title": "BOOK TITLE",
            "borrower": "BORROWER",
            "loan_date": "LOAN DATE",
            "due_date": "DUE DATE",
            "return_date": "RETURN DATE"
        }

        widths = {
            "code": 100,
            "title": 190,
            "borrower": 150,
            "loan_date": 120,
            "due_date": 120,
            "return_date": 120
        }

        for column in columns:

            table.heading(
                column,
                text=headings[column]
            )

            table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        table.tag_configure(
            "even",
            background=PANEL,
            foreground=WHITE
        )

        table.tag_configure(
            "odd",
            background="#292D34",
            foreground=WHITE
        )

        for index, row in enumerate(history):

            values = list(row)

            if values[5] is None:
                values[5] = "Not Returned"

            table.insert(
                "",
                "end",
                values=values,
                tags=(
                    "even" if index % 2 == 0 else "odd",
                )
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=table.yview,
            style="Vertical.TScrollbar"
        )

        table.configure(
            yscrollcommand=scrollbar.set
        )

        table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )


# ==========================================
# APPLICATION START
# ==========================================

if __name__ == "__main__":

    database.initialize_database()

    root = tk.Tk()

    app = LibraryApp(root)

    root.mainloop()