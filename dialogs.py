import tkinter as tk
from tkinter import messagebox
from datetime import datetime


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
        width=180,
        height=44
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

        radius = 12

        self.create_rounded_rectangle(
            2,
            2,
            self.width - 2,
            self.height - 2,
            radius,
            fill=color,
            outline=""
        )

        self.create_text(
            self.width // 2,
            self.height // 2,
            text=self.text,
            fill=WHITE,
            font=("Segoe UI", 10, "bold")
        )

    def create_rounded_rectangle(
        self,
        x1,
        y1,
        x2,
        y2,
        radius,
        **kwargs
    ):

        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]

        return self.create_polygon(
            points,
            smooth=True,
            **kwargs
        )

    def on_click(self, event):

        if self.command:
            self.command()


# ==========================================
# BASE WINDOW
# ==========================================

class BaseDialog:

    def center_window(self, parent, width, height):

        self.window.update_idletasks()

        x = parent.winfo_rootx() + (
            parent.winfo_width() - width
        ) // 2

        y = parent.winfo_rooty() + (
            parent.winfo_height() - height
        ) // 2

        self.window.geometry(
            f"{width}x{height}+{x}+{y}"
        )


# ==========================================
# BOOK DIALOG
# ==========================================

class BookDialog(BaseDialog):

    def __init__(self, parent, title, callback, book=None):

        self.callback = callback

        self.window = tk.Toplevel(parent)

        self.window.title(title)
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        self.window.configure(bg=BG)

        self.center_window(parent, 470, 410)

        # HEADER

        header = tk.Frame(
            self.window,
            bg=PANEL,
            height=85
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="▤",
            font=("Segoe UI Symbol", 25, "bold"),
            bg=PANEL,
            fg="#D0D3D9"
        ).pack(side="left", padx=(25, 12))

        tk.Label(
            header,
            text=title,
            font=("Segoe UI", 17, "bold"),
            bg=PANEL,
            fg=WHITE
        ).pack(side="left")

        # FORM

        form = tk.Frame(
            self.window,
            bg=BG
        )

        form.pack(
            padx=35,
            pady=25,
            fill="x"
        )

        self.code = self.create_field(
            form,
            "Book Code",
            0
        )

        self.title_entry = self.create_field(
            form,
            "Book Title",
            1
        )

        self.author = self.create_field(
            form,
            "Author",
            2
        )

        if book:

            self.code.insert(0, book[1])
            self.title_entry.insert(0, book[2])
            self.author.insert(0, book[3])

        # BUTTON

        button_frame = tk.Frame(
            self.window,
            bg=BG
        )

        button_frame.pack(pady=10)

        RoundedButton(
            button_frame,
            "✓   Save Book",
            self.save,
            bg_color=GREEN,
            hover_color=GREEN_HOVER,
            width=190,
            height=46
        ).pack()

        self.window.bind(
            "<Return>",
            lambda event: self.save()
        )

        self.code.focus_set()

    # ==========================================
    # INPUT FIELD
    # ==========================================

    def create_field(self, parent, label, row):

        tk.Label(
            parent,
            text=label,
            font=("Segoe UI", 10, "bold"),
            bg=BG,
            fg=MUTED
        ).grid(
            row=row,
            column=0,
            sticky="w",
            pady=12
        )

        entry = tk.Entry(
            parent,
            font=("Segoe UI", 11),
            bg=FIELD,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=0,
            width=27,
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor="#777E89"
        )

        entry.grid(
            row=row,
            column=1,
            pady=12,
            ipady=9,
            padx=(15, 0)
        )

        return entry

    # ==========================================
    # SAVE BOOK
    # ==========================================

    def save(self):

        code = self.code.get().strip()
        title = self.title_entry.get().strip()
        author = self.author.get().strip()

        if not code or not title or not author:

            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields.",
                parent=self.window
            )

            return

        self.callback(
            code,
            title,
            author
        )

        self.window.destroy()


# ==========================================
# LOAN DIALOG
# ==========================================

class LoanDialog(BaseDialog):

    def __init__(self, parent, book_id, callback):

        self.book_id = book_id
        self.callback = callback

        self.window = tk.Toplevel(parent)

        self.window.title("Borrow Book")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        self.window.configure(bg=BG)

        self.center_window(parent, 470, 440)

        # HEADER

        header = tk.Frame(
            self.window,
            bg=PANEL,
            height=85
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="↗",
            font=("Segoe UI", 25, "bold"),
            bg=PANEL,
            fg="#C6A16D"
        ).pack(side="left", padx=(25, 12))

        tk.Label(
            header,
            text="Borrow Book",
            font=("Segoe UI", 17, "bold"),
            bg=PANEL,
            fg=WHITE
        ).pack(side="left")

        # FORM

        form = tk.Frame(
            self.window,
            bg=BG
        )

        form.pack(
            padx=30,
            pady=20,
            fill="x"
        )

        self.borrower = self.create_field(
            form,
            "Borrower's Name",
            0
        )

        self.loan_date = self.create_field(
            form,
            "Loan Date",
            1
        )

        self.due_date = self.create_field(
            form,
            "Due Date",
            2
        )

        today = datetime.now().strftime(
            "%Y-%m-%d"
        )

        self.loan_date.insert(
            0,
            today
        )

        # DATE FORMAT

        tk.Label(
            self.window,
            text="Date format: YYYY-MM-DD  |  Example: 2026-12-18",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(pady=5)

        # BUTTON

        button_frame = tk.Frame(
            self.window,
            bg=BG
        )

        button_frame.pack(pady=15)

        RoundedButton(
            button_frame,
            "✓   Confirm Borrow",
            self.save,
            bg_color=ORANGE,
            hover_color=ORANGE_HOVER,
            width=210,
            height=46
        ).pack()

        self.window.bind(
            "<Return>",
            lambda event: self.save()
        )

        self.borrower.focus_set()

    # ==========================================
    # INPUT FIELD
    # ==========================================

    def create_field(self, parent, label, row):

        tk.Label(
            parent,
            text=label,
            font=("Segoe UI", 10, "bold"),
            bg=BG,
            fg=MUTED
        ).grid(
            row=row,
            column=0,
            sticky="w",
            pady=12
        )

        entry = tk.Entry(
            parent,
            font=("Segoe UI", 10),
            bg=FIELD,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=0,
            width=24,
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor="#777E89"
        )

        entry.grid(
            row=row,
            column=1,
            pady=12,
            ipady=9,
            padx=(12, 0)
        )

        return entry

    # ==========================================
    # SAVE LOAN
    # ==========================================

    def save(self):

        borrower = self.borrower.get().strip()
        loan_date = self.loan_date.get().strip()
        due_date = self.due_date.get().strip()

        if not borrower or not loan_date or not due_date:

            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields.",
                parent=self.window
            )

            return

        try:

            loan = datetime.strptime(
                loan_date,
                "%Y-%m-%d"
            )

            due = datetime.strptime(
                due_date,
                "%Y-%m-%d"
            )

            if due < loan:

                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Date",
                "Enter valid dates.\n"
                "Due date cannot be before loan date.",
                parent=self.window
            )

            return

        self.callback(
            self.book_id,
            borrower,
            loan_date,
            due_date
        )

        self.window.destroy()