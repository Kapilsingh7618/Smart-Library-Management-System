
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from db_config import create_connection

# Import Book Operations
from books import (
    add_book,
    view_books,
    search_book,
    update_book,
    delete_book
)

# =====================================
# MAIN WINDOW
# =====================================

root = tk.Tk()

root.title("Smart Library Management System")
root.geometry("1100x700")
root.config(bg="#F4F6F9")


# =====================================
# HEADER
# =====================================

header = tk.Label(
    root,
    text="SMART LIBRARY MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#1E3A5F",
    fg="white",
    pady=20
)

header.pack(fill="x")


# =====================================
# MAIN CONTAINER
# =====================================

main_frame = tk.Frame(root, bg="#F4F6F9")
main_frame.pack(fill="both", expand=True)


# =====================================
# SIDEBAR
# =====================================

sidebar = tk.Frame(
    main_frame,
    bg="#263B53",
    width=230
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


sidebar_title = tk.Label(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 16, "bold"),
    bg="#263B53",
    fg="white",
    pady=20
)

sidebar_title.pack(fill="x")


# =====================================
# CONTENT AREA
# =====================================

content_frame = tk.Frame(
    main_frame,
    bg="#F4F6F9"
)

content_frame.pack(
    side="left",
    fill="both",
    expand=True
)


# =====================================
# HELPER FUNCTIONS
# =====================================

def ask_text(title, prompt):

    return simpledialog.askstring(title, prompt, parent=root)


def ask_number(title, prompt):

    return simpledialog.askinteger(
        title,
        prompt,
        minvalue=1,
        parent=root
    )


def clear_content():

    for widget in content_frame.winfo_children():
        widget.destroy()


def show_message(text):

    messagebox.showinfo("Smart Library", text, parent=root)


def show_error(text):

    messagebox.showerror("Error", text, parent=root)


def add_action_button(parent, text, command):

    button = tk.Button(
        parent,
        text=text,
        font=("Arial", 12, "bold"),
        bg="#2874A6",
        fg="white",
        activebackground="#1B4F72",
        activeforeground="white",
        width=25,
        pady=10,
        cursor="hand2",
        command=command
    )

    button.pack(pady=8)


def create_page(title):

    clear_content()

    heading = tk.Label(
        content_frame,
        text=title,
        font=("Arial", 22, "bold"),
        bg="#F4F6F9",
        fg="#1E3A5F"
    )

    heading.pack(pady=25)


# =====================================
# DASHBOARD PAGE
# =====================================

def show_dashboard():

    create_page("Welcome to Library Dashboard")

    message = tk.Label(
        content_frame,
        text=(
            "Manage Books, Students, Issues and Returns\n"
            "using Smart Library Management System"
        ),
        font=("Arial", 14),
        bg="#F4F6F9",
        fg="#444444",
        justify="center"
    )

    message.pack(pady=30)

    add_action_button(
        content_frame,
        "View Library Statistics",
        statistics_page
    )


# =====================================
# BOOK MANAGEMENT
# =====================================

def book_page():

    create_page("BOOK MANAGEMENT")

    # ---------- BOOK ENTRY FORM ----------
    form_frame = tk.LabelFrame(
        content_frame,
        text="Add Book",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="black",
        padx=12,
        pady=8
    )
    form_frame.pack(fill="x", padx=18, pady=(0, 8))

    # Form fields
    fields_frame = tk.Frame(form_frame, bg="#F4F6F9")
    fields_frame.grid(row=0, column=0, sticky="nw")

    labels = [
        "Book ID:",
        "Book Name:",
        "Author:",
        "Category:",
        "Total Quantity:",
        "Available Qty:"
    ]

    for row, label_text in enumerate(labels):
        tk.Label(
            fields_frame,
            text=label_text,
            font=("Arial", 10),
            bg="#F4F6F9",
            anchor="w",
            width=15
        ).grid(row=row, column=0, sticky="w", padx=(0, 8), pady=3)

    book_id_var = tk.StringVar()
    book_name_var = tk.StringVar()
    author_var = tk.StringVar()
    category_var = tk.StringVar()
    total_var = tk.StringVar()
    available_var = tk.StringVar()

    book_id_entry = tk.Entry(
        fields_frame, textvariable=book_id_var,
        font=("Arial", 10), width=23, state="readonly"
    )
    book_id_entry.grid(row=0, column=1, sticky="w", pady=3)

    name_entry = tk.Entry(
        fields_frame, textvariable=book_name_var,
        font=("Arial", 10), width=23
    )
    name_entry.grid(row=1, column=1, sticky="w", pady=3)

    author_entry = tk.Entry(
        fields_frame, textvariable=author_var,
        font=("Arial", 10), width=23
    )
    author_entry.grid(row=2, column=1, sticky="w", pady=3)

    category_combo = ttk.Combobox(
        fields_frame,
        textvariable=category_var,
        values=("Python", "Java", "Web Dev", "Database", "DSA", "Other"),
        font=("Arial", 10),
        width=21
    )
    category_combo.grid(row=3, column=1, sticky="w", pady=3)

    total_entry = tk.Entry(
        fields_frame, textvariable=total_var,
        font=("Arial", 10), width=23
    )
    total_entry.grid(row=4, column=1, sticky="w", pady=3)

    def update_available_preview(event=None):
        # For a new book, available quantity starts equal to total quantity.
        # For an existing book, retain the database value until Update is saved.
        if not book_id_var.get().strip():
            available_var.set(total_var.get().strip())

    total_entry.bind("<KeyRelease>", update_available_preview)

    available_entry = tk.Entry(
        fields_frame, textvariable=available_var,
        font=("Arial", 10), width=23, state="readonly"
    )
    available_entry.grid(row=5, column=1, sticky="w", pady=3)

    # ---------- BOOK LIST ----------
    list_frame = tk.LabelFrame(
        content_frame,
        text="Books List",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="black",
        padx=8,
        pady=5
    )
    list_frame.pack(fill="both", expand=True, padx=18, pady=(0, 12))

    columns = (
        "book_id", "book_name", "author",
        "category", "total_quantity", "available_quantity"
    )

    book_table = ttk.Treeview(
        list_frame,
        columns=columns,
        show="headings",
        height=10
    )

    headings = {
        "book_id": "Book ID",
        "book_name": "Book Name",
        "author": "Author",
        "category": "Category",
        "total_quantity": "Total Qty",
        "available_quantity": "Available Qty"
    }

    widths = {
        "book_id": 65,
        "book_name": 150,
        "author": 120,
        "category": 95,
        "total_quantity": 75,
        "available_quantity": 95
    }

    for column in columns:
        book_table.heading(column, text=headings[column])
        book_table.column(column, width=widths[column], anchor="w")

    vertical_scroll = ttk.Scrollbar(
        list_frame, orient="vertical", command=book_table.yview
    )
    horizontal_scroll = ttk.Scrollbar(
        list_frame, orient="horizontal", command=book_table.xview
    )
    book_table.configure(
        yscrollcommand=vertical_scroll.set,
        xscrollcommand=horizontal_scroll.set
    )

    book_table.grid(row=0, column=0, sticky="nsew")
    vertical_scroll.grid(row=0, column=1, sticky="ns")
    horizontal_scroll.grid(row=1, column=0, sticky="ew")

    list_frame.grid_rowconfigure(0, weight=1)
    list_frame.grid_columnconfigure(0, weight=1)

    # ---------- HELPER FUNCTIONS ----------
    def get_form_values():
        name = book_name_var.get().strip()
        author = author_var.get().strip()
        category = category_var.get().strip()
        total_text = total_var.get().strip()

        if not name or not author or not category or not total_text:
            messagebox.showwarning(
                "Missing Details",
                "Please fill Book Name, Author, Category and Total Quantity.",
                parent=root
            )
            return None

        try:
            total = int(total_text)
            if total <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Invalid Quantity",
                "Total Quantity must be a positive whole number.",
                parent=root
            )
            return None

        return name, author, category, total

    def refresh_book_list():
        for item in book_table.get_children():
            book_table.delete(item)

        connection = create_connection()
        if connection is None:
            messagebox.showerror(
                "Database Error", "Could not connect to the database.", parent=root
            )
            return

        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT book_id, book_name, author, category,
                       total_quantity, available_quantity
                FROM books
                ORDER BY book_id
                """
            )
            records = cursor.fetchall()

            for book in records:
                book_table.insert("", "end", values=book)

        except Exception as error:
            messagebox.showerror(
                "Database Error", str(error), parent=root
            )
        finally:
            cursor.close()
            connection.close()

    def clear_form():
        book_id_var.set("")
        book_name_var.set("")
        author_var.set("")
        category_var.set("")
        total_var.set("")
        available_var.set("")
        for selected in book_table.selection():
            book_table.selection_remove(selected)
        name_entry.focus_set()

    def load_selected_book(event=None):
        selected = book_table.selection()
        if not selected:
            return

        values = book_table.item(selected[0], "values")
        book_id_var.set(values[0])
        book_name_var.set(values[1])
        author_var.set(values[2])
        category_var.set(values[3])
        total_var.set(values[4])
        available_var.set(values[5])

    book_table.bind("<<TreeviewSelect>>", load_selected_book)

    # ---------- ADD BOOK ----------
    def add_book_gui():
        values = get_form_values()
        if values is None:
            return

        name, author, category, total = values
        connection = create_connection()
        if connection is None:
            messagebox.showerror(
                "Database Error", "Could not connect to the database.", parent=root
            )
            return

        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO books
                    (book_name, author, category, total_quantity, available_quantity)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (name, author, category, total, total)
            )
            connection.commit()
            refresh_book_list()
            clear_form()
            messagebox.showinfo(
                "Success", "Book added successfully!", parent=root
            )
        except Exception as error:
            connection.rollback()
            messagebox.showerror("Add Book Error", str(error), parent=root)
        finally:
            cursor.close()
            connection.close()

    # ---------- UPDATE BOOK ----------
    def update_book_gui():
        selected_id = book_id_var.get().strip()
        if not selected_id:
            messagebox.showwarning(
                "Select Book", "Please select a book from the Books List first.",
                parent=root
            )
            return

        values = get_form_values()
        if values is None:
            return

        name, author, category, new_total = values
        connection = create_connection()
        if connection is None:
            messagebox.showerror(
                "Database Error", "Could not connect to the database.", parent=root
            )
            return

        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT total_quantity, available_quantity
                FROM books WHERE book_id = %s
                """,
                (selected_id,)
            )
            old_book = cursor.fetchone()

            if old_book is None:
                messagebox.showwarning(
                    "Not Found", "Book record was not found.", parent=root
                )
                return

            issued_quantity = old_book[0] - old_book[1]
            if new_total < issued_quantity:
                messagebox.showwarning(
                    "Invalid Quantity",
                    "Total Quantity cannot be less than the number of issued books.",
                    parent=root
                )
                return

            new_available = new_total - issued_quantity
            cursor.execute(
                """
                UPDATE books
                SET book_name = %s, author = %s, category = %s,
                    total_quantity = %s, available_quantity = %s
                WHERE book_id = %s
                """,
                (name, author, category, new_total, new_available, selected_id)
            )
            connection.commit()
            refresh_book_list()
            clear_form()
            messagebox.showinfo(
                "Success", "Book updated successfully!", parent=root
            )
        except Exception as error:
            connection.rollback()
            messagebox.showerror("Update Book Error", str(error), parent=root)
        finally:
            cursor.close()
            connection.close()

    # ---------- DELETE BOOK ----------
    def delete_book_gui():
        selected_id = book_id_var.get().strip()
        if not selected_id:
            messagebox.showwarning(
                "Select Book", "Please select a book from the Books List first.",
                parent=root
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete the selected book?",
            parent=root
        )
        if not confirm:
            return

        connection = create_connection()
        if connection is None:
            messagebox.showerror(
                "Database Error", "Could not connect to the database.", parent=root
            )
            return

        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT COUNT(*) FROM book_issues WHERE book_id = %s",
                (selected_id,)
            )
            issue_count = cursor.fetchone()[0]

            if issue_count > 0:
                messagebox.showwarning(
                    "Cannot Delete",
                    "This book has issue history, so it cannot be deleted.",
                    parent=root
                )
                return

            cursor.execute(
                "DELETE FROM books WHERE book_id = %s",
                (selected_id,)
            )

            if cursor.rowcount == 0:
                messagebox.showwarning(
                    "Not Found", "Book record was not found.", parent=root
                )
                return

            connection.commit()
            refresh_book_list()
            clear_form()
            messagebox.showinfo(
                "Success", "Book deleted successfully!", parent=root
            )
        except Exception as error:
            connection.rollback()
            messagebox.showerror("Delete Book Error", str(error), parent=root)
        finally:
            cursor.close()
            connection.close()

    # ---------- SEARCH BOOK ----------
    def search_book_gui():
        search_id = book_id_var.get().strip()
        if not search_id:
            messagebox.showwarning(
                "Search Book", "Enter a Book ID or select a book first.",
                parent=root
            )
            return

        for item in book_table.get_children():
            book_table.delete(item)

        connection = create_connection()
        if connection is None:
            messagebox.showerror(
                "Database Error", "Could not connect to the database.", parent=root
            )
            return

        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT book_id, book_name, author, category,
                       total_quantity, available_quantity
                FROM books WHERE book_id = %s
                """,
                (search_id,)
            )
            book = cursor.fetchone()

            if book:
                item = book_table.insert("", "end", values=book)
                book_table.selection_set(item)
                book_table.focus(item)
                load_selected_book()
            else:
                messagebox.showinfo(
                    "Search Result", "Book not found.", parent=root
                )
                refresh_book_list()
        except Exception as error:
            messagebox.showerror("Search Book Error", str(error), parent=root)
        finally:
            cursor.close()
            connection.close()

    # ---------- BUTTONS ----------
    buttons_frame = tk.Frame(form_frame, bg="#F4F6F9")
    buttons_frame.grid(row=0, column=1, padx=(35, 10), sticky="n")

    def form_button(text, command):
        tk.Button(
            buttons_frame,
            text=text,
            font=("Arial", 10),
            width=17,
            pady=5,
            bg="#E6E6E6",
            fg="black",
            activebackground="#D5D5D5",
            cursor="hand2",
            command=command
        ).pack(pady=3)

    form_button("Add Book", add_book_gui)
    form_button("Update Book", update_book_gui)
    form_button("Delete Book", delete_book_gui)
    form_button("Search Book", search_book_gui)

    # Show all database records when page opens
    refresh_book_list()


# =====================================
# STUDENT MANAGEMENT
# =====================================

def student_page():

    create_page("STUDENT MANAGEMENT")

    form_frame = tk.LabelFrame(content_frame, text="Student Details", font=("Arial", 11, "bold"),
                               bg="#F4F6F9", padx=12, pady=8)
    form_frame.pack(fill="x", padx=18, pady=(0, 8))

    fields_frame = tk.Frame(form_frame, bg="#F4F6F9")
    fields_frame.grid(row=0, column=0, sticky="nw")

    labels = ["Student ID:", "Student Name:", "Email:", "Mobile:", "Course:"]
    for row, label in enumerate(labels):
        tk.Label(fields_frame, text=label, font=("Arial", 10), bg="#F4F6F9", width=15, anchor="w").grid(row=row, column=0, sticky="w", pady=4)

    sid_var, name_var, email_var, mobile_var, course_var = [tk.StringVar() for _ in range(5)]
    tk.Entry(fields_frame, textvariable=sid_var, width=27, state="readonly").grid(row=0, column=1, pady=4)
    tk.Entry(fields_frame, textvariable=name_var, width=27).grid(row=1, column=1, pady=4)
    tk.Entry(fields_frame, textvariable=email_var, width=27).grid(row=2, column=1, pady=4)
    tk.Entry(fields_frame, textvariable=mobile_var, width=27).grid(row=3, column=1, pady=4)
    tk.Entry(fields_frame, textvariable=course_var, width=27).grid(row=4, column=1, pady=4)

    list_frame = tk.LabelFrame(content_frame, text="Students List", font=("Arial", 11, "bold"), bg="#F4F6F9", padx=8, pady=8)
    list_frame.pack(fill="both", expand=True, padx=18, pady=8)
    cols = ("student_id", "student_name", "email", "mobile", "course")
    table = ttk.Treeview(list_frame, columns=cols, show="headings", height=11)
    headings = ("Student ID", "Student Name", "Email", "Mobile", "Course")
    widths = (75, 155, 190, 115, 150)
    for col, heading, width in zip(cols, headings, widths):
        table.heading(col, text=heading)
        table.column(col, width=width, anchor="w")
    scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)
    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def clear_form():
        for var in (sid_var, name_var, email_var, mobile_var, course_var): var.set("")
        table.selection_remove(table.selection())

    def load_selected(event=None):
        selected = table.selection()
        if not selected: return
        values = table.item(selected[0], "values")
        for var, value in zip((sid_var, name_var, email_var, mobile_var, course_var), values): var.set(value)

    def refresh():
        table.delete(*table.get_children())
        connection = create_connection()
        if connection is None:
            messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT student_id, student_name, email, mobile, course FROM students ORDER BY student_id")
            for row in cursor.fetchall(): table.insert("", "end", values=row)
        except Exception as error: messagebox.showerror("Load Students Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def add_student_gui():
        name, email, mobile, course = (v.get().strip() for v in (name_var, email_var, mobile_var, course_var))
        if not all((name, email, mobile, course)):
            messagebox.showwarning("Missing Details", "Please fill all student fields.", parent=root); return
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            cursor.execute("INSERT INTO students (student_name, email, mobile, course) VALUES (%s, %s, %s, %s)", (name, email, mobile, course))
            connection.commit(); refresh(); clear_form()
            messagebox.showinfo("Success", "Student added successfully!", parent=root)
        except Exception as error:
            connection.rollback(); messagebox.showerror("Add Student Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def update_student_gui():
        if not sid_var.get(): messagebox.showwarning("Select Student", "Select a student from the list first.", parent=root); return
        values = [v.get().strip() for v in (name_var, email_var, mobile_var, course_var)]
        if not all(values): messagebox.showwarning("Missing Details", "Please fill all student fields.", parent=root); return
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            cursor.execute("UPDATE students SET student_name=%s, email=%s, mobile=%s, course=%s WHERE student_id=%s", (*values, sid_var.get()))
            if cursor.rowcount == 0: messagebox.showinfo("No Changes", "No record changed.", parent=root)
            connection.commit(); refresh(); clear_form()
            messagebox.showinfo("Success", "Student updated successfully!", parent=root)
        except Exception as error:
            connection.rollback(); messagebox.showerror("Update Student Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def delete_student_gui():
        if not sid_var.get(): messagebox.showwarning("Select Student", "Select a student from the list first.", parent=root); return
        if not messagebox.askyesno("Confirm Delete", "Delete this student record?", parent=root): return
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT COUNT(*) FROM book_issues WHERE student_id=%s", (sid_var.get(),))
            if cursor.fetchone()[0] > 0:
                messagebox.showwarning("Cannot Delete", "This student has issue history and cannot be deleted.", parent=root); return
            cursor.execute("DELETE FROM students WHERE student_id=%s", (sid_var.get(),))
            connection.commit(); refresh(); clear_form()
            messagebox.showinfo("Success", "Student deleted successfully!", parent=root)
        except Exception as error:
            connection.rollback(); messagebox.showerror("Delete Student Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def search_student_gui():
        search_id = sid_var.get().strip()
        if not search_id: messagebox.showwarning("Search", "Enter Student ID or select a student.", parent=root); return
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT student_id, student_name, email, mobile, course FROM students WHERE student_id=%s", (search_id,))
            row = cursor.fetchone(); table.delete(*table.get_children())
            if row:
                item = table.insert("", "end", values=row); table.selection_set(item); table.focus(item); load_selected()
            else: messagebox.showinfo("Search Result", "Student not found.", parent=root); refresh()
        except Exception as error: messagebox.showerror("Search Student Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    buttons = tk.Frame(form_frame, bg="#F4F6F9"); buttons.grid(row=0, column=1, padx=(35, 10), sticky="n")
    def form_button(label, command):
        tk.Button(buttons, text=label, width=17, pady=5, bg="#E6E6E6", cursor="hand2", command=command).pack(pady=3)
    form_button("Add Student", add_student_gui); form_button("Update Student", update_student_gui)
    form_button("Delete Student", delete_student_gui); form_button("Search Student", search_student_gui)
    form_button("Refresh", refresh); form_button("Clear", clear_form)
    table.bind("<<TreeviewSelect>>", load_selected)
    refresh()


# =====================================
# ISSUE AND RETURN MANAGEMENT
# =====================================

def issue_return_page():

    create_page("BOOK ISSUE & RETURN")
    form_frame = tk.LabelFrame(content_frame, text="Issue / Return Details", font=("Arial", 11, "bold"), bg="#F4F6F9", padx=12, pady=8)
    form_frame.pack(fill="x", padx=18, pady=(0, 8))
    fields = tk.Frame(form_frame, bg="#F4F6F9"); fields.grid(row=0, column=0, sticky="nw")
    labels = ["Issue ID:", "Student ID:", "Book ID:", "Issue Date:", "Due Date:", "Actual Return:", "Status:"]
    for r, label in enumerate(labels): tk.Label(fields, text=label, font=("Arial", 10), bg="#F4F6F9", width=15, anchor="w").grid(row=r, column=0, sticky="w", pady=3)
    from datetime import date, timedelta
    issue_id_var, student_var, book_var, issue_date_var, due_date_var, actual_var, status_var = [tk.StringVar() for _ in range(7)]
    tk.Entry(fields, textvariable=issue_id_var, width=25, state="readonly").grid(row=0, column=1, pady=3)
    student_combo = ttk.Combobox(fields, textvariable=student_var, width=23, state="readonly")
    student_combo.grid(row=1, column=1, pady=3)
    book_combo = ttk.Combobox(fields, textvariable=book_var, width=23, state="readonly")
    book_combo.grid(row=2, column=1, pady=3)
    for r, var in ((3, issue_date_var), (4, due_date_var), (5, actual_var), (6, status_var)):
        tk.Entry(fields, textvariable=var, width=25, state="readonly").grid(row=r, column=1, pady=3)

    list_frame = tk.LabelFrame(content_frame, text="Issue Records", font=("Arial", 11, "bold"), bg="#F4F6F9", padx=8, pady=8)
    list_frame.pack(fill="both", expand=True, padx=18, pady=8)
    cols = ("issue_id", "student_id", "student_name", "book_id", "book_name", "issue_date", "return_date", "actual_return_date", "status")
    table = ttk.Treeview(list_frame, columns=cols, show="headings", height=10)
    headings = ("Issue ID", "Student ID", "Student", "Book ID", "Book", "Issue Date", "Due Date", "Actual Return", "Status")
    widths = (60, 70, 110, 60, 120, 85, 85, 95, 75)
    for col, heading, width in zip(cols, headings, widths): table.heading(col, text=heading); table.column(col, width=width, anchor="w")
    scroll = ttk.Scrollbar(list_frame, orient="vertical", command=table.yview); table.configure(yscrollcommand=scroll.set)
    table.pack(side="left", fill="both", expand=True); scroll.pack(side="right", fill="y")

    student_map, book_map = {}, {}
    def load_dropdowns():
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT student_id, student_name FROM students ORDER BY student_id")
            students = cursor.fetchall(); student_map.clear(); student_map.update({f"{r[0]} - {r[1]}": r[0] for r in students})
            student_combo["values"] = list(student_map.keys())
            cursor.execute("SELECT book_id, book_name, available_quantity FROM books ORDER BY book_id")
            books = cursor.fetchall(); book_map.clear(); book_map.update({f"{r[0]} - {r[1]} (Available: {r[2]})": r[0] for r in books})
            book_combo["values"] = list(book_map.keys())
        except Exception as error: messagebox.showerror("Load Dropdowns Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def clear_form():
        for var in (issue_id_var, student_var, book_var, issue_date_var, due_date_var, actual_var, status_var): var.set("")
        table.selection_remove(table.selection())

    def load_selected(event=None):
        selected = table.selection()
        if not selected: return
        row = table.item(selected[0], "values")
        issue_id_var.set(row[0]); student_var.set(f"{row[1]} - {row[2]}"); book_var.set(f"{row[3]} - {row[4]}")
        issue_date_var.set(row[5]); due_date_var.set(row[6]); actual_var.set(row[7] or ""); status_var.set(row[8])

    def refresh():
        table.delete(*table.get_children())
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            cursor.execute("""SELECT bi.issue_id, bi.student_id, s.student_name, bi.book_id, b.book_name,
                              bi.issue_date, bi.return_date, bi.actual_return_date, bi.status
                              FROM book_issues bi JOIN students s ON bi.student_id=s.student_id
                              JOIN books b ON bi.book_id=b.book_id ORDER BY bi.issue_id DESC""")
            for row in cursor.fetchall(): table.insert("", "end", values=row)
        except Exception as error: messagebox.showerror("Load Issue Records Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def issue_book_gui():
        student_id = student_map.get(student_var.get()); book_id = book_map.get(book_var.get())
        if student_id is None or book_id is None: messagebox.showwarning("Missing Selection", "Please select both Student and Book.", parent=root); return
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            connection.start_transaction()
            cursor.execute("SELECT available_quantity FROM books WHERE book_id=%s FOR UPDATE", (book_id,)); record = cursor.fetchone()
            if record is None: raise ValueError("Book not found.")
            if record[0] <= 0: raise ValueError("This book is currently not available.")
            today = date.today(); due = today + timedelta(days=7)
            cursor.execute("INSERT INTO book_issues (student_id, book_id, issue_date, return_date, status) VALUES (%s,%s,%s,%s,'Issued')", (student_id, book_id, today, due))
            cursor.execute("UPDATE books SET available_quantity=available_quantity-1 WHERE book_id=%s", (book_id,))
            connection.commit(); refresh(); load_dropdowns(); clear_form()
            messagebox.showinfo("Success", f"Book issued successfully!\nIssue Date: {today}\nDue Date: {due}", parent=root)
        except Exception as error:
            connection.rollback(); messagebox.showerror("Issue Book Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def return_book_gui():
        if not issue_id_var.get(): messagebox.showwarning("Select Record", "Select an issue record from the table first.", parent=root); return
        if status_var.get() == "Returned": messagebox.showwarning("Already Returned", "This issue record has already been returned.", parent=root); return
        if not messagebox.askyesno("Confirm Return", "Mark this book as returned?", parent=root): return
        connection = create_connection()
        if connection is None: messagebox.showerror("Database Error", "Could not connect to database.", parent=root); return
        cursor = connection.cursor()
        try:
            connection.start_transaction()
            cursor.execute("SELECT book_id, status FROM book_issues WHERE issue_id=%s FOR UPDATE", (issue_id_var.get(),)); record = cursor.fetchone()
            if record is None: raise ValueError("Issue record not found.")
            if record[1] == "Returned": raise ValueError("This book has already been returned.")
            today = date.today()
            cursor.execute("UPDATE book_issues SET status='Returned', actual_return_date=%s WHERE issue_id=%s", (today, issue_id_var.get()))
            cursor.execute("UPDATE books SET available_quantity=available_quantity+1 WHERE book_id=%s AND available_quantity < total_quantity", (record[0],))
            if cursor.rowcount == 0: raise ValueError("Available quantity could not be updated. Please check book stock.")
            connection.commit(); refresh(); load_dropdowns(); clear_form()
            messagebox.showinfo("Success", f"Book returned successfully!\nReturn Date: {today}", parent=root)
        except Exception as error:
            connection.rollback(); messagebox.showerror("Return Book Error", str(error), parent=root)
        finally: cursor.close(); connection.close()

    def search_issue_gui():
        query = issue_id_var.get().strip()
        if not query: messagebox.showwarning("Search", "Select an issue record or enter an Issue ID.", parent=root); return
        for item in table.get_children():
            if str(table.item(item, "values")[0]) != query: table.delete(item)

    buttons = tk.Frame(form_frame, bg="#F4F6F9"); buttons.grid(row=0, column=1, padx=(35, 10), sticky="n")
    def form_button(label, command): tk.Button(buttons, text=label, width=17, pady=5, bg="#E6E6E6", cursor="hand2", command=command).pack(pady=3)
    form_button("Issue Book", issue_book_gui); form_button("Return Book", return_book_gui)
    form_button("Search Issue", search_issue_gui); form_button("Refresh", lambda: (load_dropdowns(), refresh())); form_button("Clear", clear_form)
    table.bind("<<TreeviewSelect>>", load_selected)
    load_dropdowns(); refresh()


# =====================================
# DSA OPERATIONS
# =====================================

def dsa_page():
    create_page("SEARCH & SORT (DSA) OPERATIONS")

    control_frame = tk.LabelFrame(
        content_frame, text="DSA Controls", font=("Arial", 11, "bold"),
        bg="#F4F6F9", padx=12, pady=10
    )
    control_frame.pack(fill="x", padx=18, pady=(0, 8))

    tk.Label(control_frame, text="Select Operation:", font=("Arial", 10),
             bg="#F4F6F9").grid(row=0, column=0, padx=5, pady=6, sticky="w")
    operation_var = tk.StringVar(value="Linear Search - Books")
    operation_combo = ttk.Combobox(
        control_frame, textvariable=operation_var, state="readonly", width=28,
        values=("Linear Search - Books", "Bubble Sort - Students", "Category-wise Book Count")
    )
    operation_combo.grid(row=0, column=1, padx=5, pady=6, sticky="w")

    tk.Label(control_frame, text="Book Name:", font=("Arial", 10),
             bg="#F4F6F9").grid(row=1, column=0, padx=5, pady=6, sticky="w")
    search_var = tk.StringVar()
    search_entry = tk.Entry(control_frame, textvariable=search_var, width=31, font=("Arial", 10))
    search_entry.grid(row=1, column=1, padx=5, pady=6, sticky="w")

    result_frame = tk.LabelFrame(
        content_frame, text="DSA Results", font=("Arial", 11, "bold"),
        bg="#F4F6F9", padx=8, pady=8
    )
    result_frame.pack(fill="both", expand=True, padx=18, pady=(0, 12))

    columns = ("record_id", "record_name", "record_detail")
    table = ttk.Treeview(result_frame, columns=columns, show="headings", height=13)
    for col, heading, width in zip(columns, ("ID", "Book / Student / Category", "Details / Count"), (100, 300, 300)):
        table.heading(col, text=heading)
        table.column(col, width=width, anchor="w")
    y_scroll = ttk.Scrollbar(result_frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=y_scroll.set)
    table.pack(side="left", fill="both", expand=True)
    y_scroll.pack(side="right", fill="y")

    def clear_results():
        table.delete(*table.get_children())

    def run_operation():
        operation = operation_var.get()
        clear_results()
        connection = create_connection()
        if connection is None:
            messagebox.showerror("Database Error", "Could not connect to database.", parent=root)
            return
        cursor = connection.cursor()
        try:
            if operation == "Linear Search - Books":
                target = search_var.get().strip().casefold()
                if not target:
                    messagebox.showwarning("Search Required", "Enter a book name to search.", parent=root)
                    return
                cursor.execute("SELECT book_id, book_name, author, category, available_quantity FROM books ORDER BY book_id")
                records = cursor.fetchall()
                # Linear Search: compare each book name one by one.
                found = []
                for record in records:
                    if target in str(record[1]).casefold():
                        found.append(record)
                for record in found:
                    table.insert("", "end", values=(record[0], record[1], f"Author: {record[2]} | Category: {record[3]} | Available: {record[4]}"))
                if found:
                    messagebox.showinfo("Linear Search", f"{len(found)} matching book(s) found.", parent=root)
                else:
                    messagebox.showinfo("Linear Search", "No matching book found.", parent=root)

            elif operation == "Bubble Sort - Students":
                cursor.execute("SELECT student_id, student_name, email, mobile, course FROM students")
                records = list(cursor.fetchall())
                # Bubble Sort: sort student records by student name.
                n = len(records)
                for i in range(n):
                    for j in range(0, n - i - 1):
                        if str(records[j][1]).casefold() > str(records[j + 1][1]).casefold():
                            records[j], records[j + 1] = records[j + 1], records[j]
                for record in records:
                    table.insert("", "end", values=(record[0], record[1], f"{record[2]} | {record[3]} | {record[4]}"))
                messagebox.showinfo("Bubble Sort", "Student records sorted by name (A to Z).", parent=root)

            else:
                cursor.execute("SELECT category, COUNT(*) FROM books GROUP BY category ORDER BY category")
                records = cursor.fetchall()
                for category, count in records:
                    table.insert("", "end", values=("-", category, f"{count} book title(s)"))
                if not records:
                    messagebox.showinfo("Category Count", "No book categories found.", parent=root)
        except Exception as error:
            messagebox.showerror("DSA Operation Error", str(error), parent=root)
        finally:
            cursor.close()
            connection.close()

    def refresh_page():
        search_var.set("")
        clear_results()
        operation_combo.set("Linear Search - Books")

    button_frame = tk.Frame(control_frame, bg="#F4F6F9")
    button_frame.grid(row=0, column=2, rowspan=2, padx=25, sticky="n")
    tk.Button(button_frame, text="Run Operation", width=17, pady=6, bg="#2874A6", fg="white",
              cursor="hand2", command=run_operation).pack(pady=4)
    tk.Button(button_frame, text="Refresh", width=17, pady=6, cursor="hand2",
              command=refresh_page).pack(pady=4)
    tk.Button(button_frame, text="Clear Results", width=17, pady=6, cursor="hand2",
              command=clear_results).pack(pady=4)
    operation_combo.bind("<<ComboboxSelected>>", lambda event: search_entry.config(
        state="normal" if operation_var.get() == "Linear Search - Books" else "disabled"))
    search_entry.bind("<Return>", lambda event: run_operation())


# =====================================
# LIBRARY STATISTICS
# =====================================

def statistics_page():
    create_page("LIBRARY STATISTICS DASHBOARD")

    cards_frame = tk.Frame(content_frame, bg="#F4F6F9")
    cards_frame.pack(fill="x", padx=18, pady=(0, 12))

    stat_labels = ["Total Book Titles", "Total Book Copies", "Available Copies",
                   "Total Students", "Currently Issued", "Returned Books"]
    stat_values = {}
    for index, label in enumerate(stat_labels):
        card = tk.LabelFrame(cards_frame, text=label, font=("Arial", 10, "bold"),
                             bg="white", fg="#1E3A5F", padx=8, pady=8)
        card.grid(row=index // 3, column=index % 3, padx=6, pady=6, sticky="nsew")
        value_label = tk.Label(card, text="0", font=("Arial", 20, "bold"),
                               bg="white", fg="#2874A6", width=12, pady=8)
        value_label.pack()
        stat_values[label] = value_label
    for column in range(3):
        cards_frame.grid_columnconfigure(column, weight=1)

    details_frame = tk.LabelFrame(content_frame, text="Library Statistics Details",
                                  font=("Arial", 11, "bold"), bg="#F4F6F9", padx=8, pady=8)
    details_frame.pack(fill="both", expand=True, padx=18, pady=(0, 8))

    columns = ("metric", "value", "description")
    table = ttk.Treeview(details_frame, columns=columns, show="headings", height=9)
    for col, heading, width in zip(columns, ("Metric", "Value", "Description"), (220, 120, 470)):
        table.heading(col, text=heading)
        table.column(col, width=width, anchor="w")
    y_scroll = ttk.Scrollbar(details_frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=y_scroll.set)
    table.pack(side="left", fill="both", expand=True)
    y_scroll.pack(side="right", fill="y")

    def refresh_statistics():
        table.delete(*table.get_children())
        connection = create_connection()
        if connection is None:
            messagebox.showerror("Database Error", "Could not connect to database.", parent=root)
            return
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT COUNT(*), COALESCE(SUM(total_quantity), 0), COALESCE(SUM(available_quantity), 0) FROM books")
            book_titles, total_copies, available_copies = cursor.fetchone()
            cursor.execute("SELECT COUNT(*) FROM students")
            total_students = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM book_issues WHERE status='Issued'")
            currently_issued = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM book_issues WHERE status='Returned'")
            returned_books = cursor.fetchone()[0]

            values = {
                "Total Book Titles": book_titles,
                "Total Book Copies": total_copies,
                "Available Copies": available_copies,
                "Total Students": total_students,
                "Currently Issued": currently_issued,
                "Returned Books": returned_books
            }
            for label, value in values.items():
                stat_values[label].config(text=str(value))
                table.insert("", "end", values=(label, value, "Current value from the library database"))

            cursor.execute("SELECT category, COUNT(*), COALESCE(SUM(total_quantity),0) FROM books GROUP BY category ORDER BY category")
            for category, titles, copies in cursor.fetchall():
                table.insert("", "end", values=(f"Category: {category}", titles, f"{copies} total copies across {titles} title(s)"))

            cursor.execute("SELECT status, COUNT(*) FROM book_issues GROUP BY status ORDER BY status")
            for status, count in cursor.fetchall():
                table.insert("", "end", values=(f"Issue Status: {status}", count, "Number of issue records"))
        except Exception as error:
            messagebox.showerror("Statistics Error", str(error), parent=root)
        finally:
            cursor.close()
            connection.close()

    tk.Button(content_frame, text="Refresh Statistics", font=("Arial", 10, "bold"),
              width=20, pady=7, bg="#2874A6", fg="white", cursor="hand2",
              command=refresh_statistics).pack(pady=(0, 12))
    refresh_statistics()


# =====================================
# SIDEBAR NAVIGATION
# =====================================

menu_items = [
    ("Dashboard", show_dashboard),
    ("Book Management", book_page),
    ("Student Management", student_page),
    ("Issue & Return", issue_return_page),
    ("Search & Sort (DSA)", dsa_page),
    ("View Statistics", statistics_page)
]


for menu_name, menu_function in menu_items:

    add_action_button(
        sidebar,
        menu_name,
        menu_function
    )


# =====================================
# EXIT BUTTON
# =====================================

def exit_application():

    confirm = messagebox.askyesno(
        "Exit",
        "Do you want to close Smart Library Management System?",
        parent=root
    )

    if confirm:
        root.destroy()


exit_button = tk.Button(
    sidebar,
    text="EXIT",
    font=("Arial", 12, "bold"),
    bg="#C0392B",
    fg="white",
    width=25,
    pady=10,
    command=exit_application
)

exit_button.pack(side="bottom", pady=20)


# =====================================
# DEFAULT PAGE
# =====================================

show_dashboard()


# =====================================
# RUN APPLICATION
# =====================================

root.mainloop()
