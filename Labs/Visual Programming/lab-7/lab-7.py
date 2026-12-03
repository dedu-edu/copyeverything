


import tkinter as tk
import os
from tkinter import messagebox, filedialog
from tkinter.scrolledtext import ScrolledText

root = tk.Tk()
root.title("Untitled")
root.geometry("800x500")

# variables
current_file_path = ""
is_changed = False

# helpers
def update_title():
    if current_file_path:
        name = os.path.basename(current_file_path)
    else:
        name = "Untitled"
    root.title(name + ("*" if is_changed else ""))

def update_footer():
    count = len(text.get("1.0", "end-1c"))
    footer_label.config(text=f"UTF-8 | {count} chars")

# functions
def on_change(event):
    global is_changed
    if not text.edit_modified():
        return
    is_changed = True
    update_title()
    update_footer()
    text.edit_modified(False)

def write_utf8(path, value):
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as file:
            file.write(value)
        os.replace(tmp, path)
    except OSError:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except OSError:
                pass
        raise

def write_to_file(path):
    global current_file_path, is_changed
    try:
        write_utf8(path, text.get("1.0", "end-1c"))
    except OSError as error:
        messagebox.showerror("Save failed", f"Could not save the file:\n{error}")
        return False

    current_file_path = path
    is_changed = False
    text.edit_modified(False)
    update_title()
    return True

def save_as():
    path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt"), ("All files", "*.*")],)
    if not path:
        return False
    return write_to_file(path)

def save_file():
    if current_file_path and os.path.exists(current_file_path):
        return write_to_file(current_file_path)
    return save_as()

def can_discard():
    if not is_changed:
        return True
    answer = messagebox.askyesnocancel("Unsaved changes", "Would you like to save the unsaved changes?")
    if answer is None:
        return False
    if answer:
        return save_file()
    return True

def new_file():
    global current_file_path, is_changed
    if not can_discard():
        return
    text.delete("1.0", tk.END)
    text.edit_reset()
    text.edit_modified(False)
    current_file_path = ""
    is_changed = False
    update_title()
    update_footer()

def open_file():
    global current_file_path, is_changed
    if not can_discard():
        return
    path = filedialog.askopenfilename(
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if not path:
        return

    try:
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()
    except (UnicodeDecodeError, OSError) as error:
        messagebox.showerror("Open failed", f"Could not open the file:\n{error}")
        return
    text.delete("1.0", tk.END)
    text.insert("1.0", content)
    text.edit_reset()  
    text.edit_modified(False)
    current_file_path = path
    is_changed = False
    update_title()
    update_footer()

def exit_app():
    if can_discard():
        root.destroy()

def shortcut(func):
    def wrapper(event):
        func()
        return "break"
    return wrapper

# Menu options
menu_options = tk.Menu(root)
file_options = tk.Menu(menu_options, tearoff=0)

menu_options.add_cascade(label="File", menu=file_options)
file_options.add_command(label="New File", accelerator="Ctrl+N", command=new_file)
file_options.add_command(label="Open File", accelerator="Ctrl+O", command=open_file)
file_options.add_command(label="Save File", accelerator="Ctrl+S", command=save_file)
file_options.add_command(label="Save As", accelerator="Ctrl+Shift+S", command=save_as)
file_options.add_separator()
file_options.add_command(label="Exit", command=exit_app)

root.config(menu=menu_options)

# Text edit section
text = ScrolledText(root, wrap="word", undo=True)
text.pack(padx=10, pady=10, fill="both", expand=True)
text.bind("<<Modified>>", on_change)
text.focus_set()

# Footer
footer_label = tk.Label(root, text="UTF-8 | 0 chars", anchor="w")
footer_label.pack(padx=10, pady=10, fill="x")

# bind
for widget in (text, root):
    widget.bind("<Control-n>", shortcut(new_file))
    widget.bind("<Control-o>", shortcut(open_file))
    widget.bind("<Control-s>", shortcut(save_file))
    widget.bind("<Control-Shift-S>", shortcut(save_as))
root.protocol("WM_DELETE_WINDOW", exit_app)

root.mainloop()