import tkinter as tk
import sqlite3
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Student Management UI")
root.geometry("650x500")
root.resizable(False, False)
root.columnconfigure(0, weight=5)
root.columnconfigure(1, weight=4)

#Const values
DB_PATH = "student_data.db"

#Variables
changes = []

#tk Variables
search_name = tk.StringVar()
order_by = tk.StringVar()
order_mode = tk.StringVar()

#Functions
def read_data():
    order = order_by.get()
    mode = order_mode.get()
    search_text = search_name.get().lower()

    query = "SELECT * FROM students"
    if order in ("ID", "Name", "Course") and mode in ("Ascending", "Descending"):
        if mode == "Ascending":
            query = query + f" ORDER BY {order} ASC"
        else:
            query = query + f" ORDER BY {order} DESC"

    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    cursor.execute(query)
    table = cursor.fetchall()
    con.close()
    if not table:
        messagebox.showwarning("Table doesnt exist", "table is not created or path is wrong")
        return

    result = []
    for row in table:
        if search_text in row[1].lower():
            result.append(row)
    show_result(result)
    root.after(1000, read_data)

def add_data():
    name = get_name_entry()
    course = get_course_entry()
    if not name or not course:
        return
    changes.append(["insert", (name, course)])
    save_data()
    name_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)

def delete_data():
    result = get_selected()
    if not result:
        messagebox.showwarning("Empty selection", "Cannot delete while none selected")
        return
    
    selected_row = result

    is_delete = messagebox.askyesno("Deletion of row", "Do u really want to delete this row?")
    if is_delete:
        changes.append(["delete", (selected_row[0],)])
        save_data()

def edit_data():
    global changes
    result = get_selected()
    if not result:
        messagebox.showwarning("Empty selection", "Cannot edit while none selected")
        return
    
    selected_row = result

    new_name = get_name_entry()
    new_course = get_course_entry()
    if not new_name or not new_course:
        return

    changes.append(["update", (new_name, new_course, selected_row[0]) ])
    save_data()

def save_data():
    global changes
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    for change in changes:
        if change[0] == "insert":
            cursor.execute("""INSERT INTO students (Name, Course) VALUES (?, ?)""", change[1])
        elif change[0] == "delete":
            cursor.execute("""DELETE FROM students WHERE ID = ?""", change[1])
        elif change[0] == "update":
            cursor.execute("""UPDATE students SET Name = ?, Course = ? WHERE ID = ?""", change[1])
    con.commit()
    con.close()
    changes = []
    read_data()

def get_name_entry():
    name = name_entry.get().strip()
    if not name:
        messagebox.showwarning("Name field invalid", "Please enter a valid name")
        return False
    return name

def get_course_entry():
    try:
        course = int(course_entry.get().strip())
    except ValueError:
        messagebox.showwarning("Course field invalid", "Please enter a valid course")
        return False
    if course > 5 or course < 1:
        messagebox.showwarning("Course field invalid", "Please enter a valid course")
        return False
    return course

def get_selected():
    selected_id = treeview.selection()
    if not selected_id:
        return
    selected_row = treeview.item(selected_id[0])["values"]
    return selected_row

def on_select(event):
    selected_row = get_selected()
    if not selected_row:
        return
    name_entry.delete(0, tk.END)
    name_entry.insert(0, selected_row[2])
    course_entry.delete(0, tk.END)
    course_entry.insert(0, selected_row[3])

def on_close():
    global changes
    if not changes:
        root.destroy()
        return
    is_save = messagebox.askyesno("Unsaved Changes", "Would u like to save the unsaved changes?")
    if is_save:
        save_data()
    root.destroy()

def search_by_name(*args):
    read_data()

def clear_treeview():
    row_ids = treeview.get_children()
    for i in range(len(row_ids)):
        treeview.delete(row_ids[i])

def show_result(result):
    clear_treeview()
    for i in range(len(result)):
        treeview.insert("", "end", values=(result[i][0], i+1, result[i][1], result[i][2]))

def order_data(event=None):
    read_data()

#Header section
header_label = tk.Label(root, text="Student Management UI", font=("Arial", 19), bg="blue", anchor="w")
header_label.grid(row=0, column=0, padx=10, pady=10, sticky="nsew", columnspan=2)

#Name frame/widgets
name_frame = tk.Frame(root)
name_frame.grid(row=1, column=0, columnspan=2, sticky="nsew")
name_frame.columnconfigure(0, weight=2)
name_frame.columnconfigure(1, weight=3)

name_label = tk.Label(name_frame, text="Name: ", font=("Arial", 14), anchor="center")
name_label.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

name_entry = tk.Entry(name_frame)
name_entry.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

#Course frame/widgets
course_frame = tk.Frame(root)
course_frame.grid(row=2, column=0, columnspan=2, sticky="nsew")
course_frame.columnconfigure(0, weight=2)
course_frame.columnconfigure(1, weight=3)

course_label = tk.Label(course_frame, text="Course: ", font=("Arial", 14), anchor="center")
course_label.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

course_entry = tk.Entry(course_frame)
course_entry.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

#Treeview and Scrollbar section
tree_frame = tk.Frame(root)
tree_frame.grid(row=3, column=0, padx=10, pady=10, sticky="nsew")
tree_frame.columnconfigure(0, weight=1)

treeview = ttk.Treeview(tree_frame, columns=("SQL ID", "ID", "Name", "Course"), displaycolumns=("ID", "Name", "Course"), show="headings")
scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=treeview.yview)

treeview.heading("ID", text="ID")
treeview.heading("Name", text="Name")
treeview.heading("Course", text="Course")

treeview.column("ID", width=50, anchor="center")
treeview.column("Name", width=120, anchor="center")
treeview.column("Course", width=120, anchor="center")

read_data()

treeview.configure(yscrollcommand=scrollbar.set)
treeview.bind("<<TreeviewSelect>>", on_select)

treeview.grid(row=0, column=0, sticky="e")
scrollbar.grid(row=0, column=1)

#Search frame/widget
search_frame = tk.Frame(root)
search_frame.grid(row=3, column=1, sticky="nsew")

search_label = tk.Label(search_frame, text="Search: ")
search_label.pack(padx=10, pady=10)

search_entry = tk.Entry(search_frame, textvariable=search_name, width=20)
search_entry.pack(padx=10, pady=10)

search_name.trace_add("write", search_by_name)

#Order widget
order_by_label = tk.Label(search_frame, text="Order by: ")
order_by_label.pack(padx=10, pady=10)

order_by_combobox = ttk.Combobox(search_frame, width=20, textvariable=order_by, state="readonly")
order_by_combobox['values'] = ('ID', 'Name', "Course", "None")
order_by_combobox.pack(padx=10, pady=10)
order_by_combobox.bind("<<ComboboxSelected>>", order_data)

order_mode_label = tk.Label(search_frame, text="Order mode: ")
order_mode_label.pack(padx=10, pady=10)

order_mode_combobox = ttk.Combobox(search_frame, width=20, textvariable=order_mode, state="readonly")
order_mode_combobox['values'] = ("Ascending", "Descending", "None")
order_mode_combobox.pack(padx=10, pady=10)
order_mode_combobox.bind("<<ComboboxSelected>>", order_data)

#Buttons
buttons_frame = tk.Frame(root)
buttons_frame.grid(row=4, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
buttons_frame.columnconfigure((0,1,2), weight=1)

add_button = tk.Button(buttons_frame, text="Add", bg="blue", command=add_data)
add_button.grid(row=0, column=0, padx=10)

delete_button = tk.Button(buttons_frame, text="Delete", bg="blue", command=delete_data)
delete_button.grid(row=0, column=1, padx=10)

edit_button = tk.Button(buttons_frame, text="Edit", bg="blue", command=edit_data)
edit_button.grid(row=0, column=2, padx=10)

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()