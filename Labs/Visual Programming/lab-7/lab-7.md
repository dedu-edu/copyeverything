# Лабораторын ажил №7

## Визуал програмчлал

Оюутан: Г.Хосбаяр

Анги: 4-4

Огноо: 2026/12/02

## 1. Ажлын зорилго

Python-ны `tkinter` сан ашиглан тэмдэглэл бичих, UTF-8 текст файл нээх, хадгалах жижиг текст засварлагч (Text Editor) бүтээх. Хэрэглэгч New, Open эсвэл Exit сонгоход хадгалаагүй өөрчлөлтийг хадгалах, шинэ файл үүсгэх, шинэ нэрээр хадгалах гэх мэт үйлдлүүдийг хийж чаддаг байх ёстой.

## 2. Хэрэгжүүлсэн UI

Цонх нь гурван үндсэн хэсгээс бүрдэнэ:

## 3. Эх код

```python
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
```

## 4. Туршилтын үр дүн

Доорх хүснэгтийн "Гарсан үр дүн" баганыг програмыг өөрөө ажиллуулж туршсаны дараа бөглөнө (PASS / FAIL ба ажигласан зүйл).

|Туршилтын дугаар|Туршилтын нэр|Үр дүн гарвал зохих|Гарсан үр дүн|
|:--------------:|:-----------:|:-----------------:|:-----------:|
|T-1|Монгол UTF-8|`Өө Үү Монгол 123` гэж бичээд Save, дараа нь дахин Open хийхэд текст яг адил байна; гарчгийн `*` арилсан байна||
|T-2|Save As|`a.txt` нээгээд `b.txt` болгон хадгалахад `b.txt` идэвхтэй файл болно; `a.txt` өөрчлөгдөхгүй||
|T-3|Cancel хаалт|Текст өөрчлөөд Exit → Cancel дарахад цонх нээлттэй, текст хэвээр үлдэнэ||
|T-4|Yes ба Cancel|Текст өөрчлөөд Exit → Yes → хадгалах цонхонд Cancel дарахад цонх хаагдахгүй||
|T-5|No сонголт|Текст өөрчлөөд New → No дарахад хоосон шинэ баримт нээгдэнэ, гарчиг `Untitled`||
|T-6|Буруу UTF-8|UTF-8 биш файл Open хийхэд алдааны цонх гарч, одоогийн текст үлдэнэ||
|T-7|Бичих эрхгүй|Бичих эрхгүй хавтсанд Save As хийхэд алдааны цонх гарч, `*` (өөрчлөгдсөн төлөв) хэвээр үлдэнэ||
|T-8|Undo ба shortcut|Бичээд Ctrl+Z хийхэд текст буцна; Ctrl+S нэг удаа дарахад файл хадгалагдаж `*` арилна||

## 5. Гарсан алдаанууд болон зассан арга

|Асуудлын дугаар|Асуудлын нэр|Шийдэл|
|:-------------:|:----------:|:----:|
|A-1|`TclError: bad file type "*.txt"` — Open цонх нээгдэхгүй, алдаа гарсан|`filetypes`-д нэг мөр жагсаалт (`["Text files", "*.txt"]`) өгсөн нь буруу байсан. Мөр бүр `(нэр, өргөтгөл)` хос байх ёстой тул `[("Text files", "*.txt")]` гэж засав|
|A-2|Хоосон биеттэй функц (`new_file`, `save_as`) байсан тул програм эхлэхээс өмнө синтакс алдаа өгсөн|Функцийн бие нэмж бичсэн (эхлээд түр `pass`, дараа нь жинхэнэ код)|
|A-3|`<<Modified>>` үйл явдал зөвхөн эхний удаа ажиллаж, тэмдэгтийн тоо шинэчлэгдэхгүй байсан|Tk нь "modified" тугийг False болтол дахин event өгдөггүй. Callback-ийн төгсгөлд `text.edit_modified(False)` дуудаж, `edit_modified()`-ээр хамгаалалт хийсэн|
|A-4|Save File үргэлж файл сонгох цонх гаргадаг байсан|`save_as` (үргэлж зам асууна) ба `save_file` (зам байвал шууд бичнэ, байхгүй эсвэл файл устсан бол Save As руу шилжинэ) гэж хоёр тусад нь салгасан|
|A-5|Хадгалаагүй өөрчлөлтийн асуултад Cancel сонголт байгаагүй (`askyesno`), Yes дараад хадгалах цонхонд Cancel дарсан ч текст устдаг байсан|`askyesnocancel` ашиглан `None` = Cancel, `False` = No, `True` = Yes гэж ялгав. `save_file` / `save_as` нь True / False буцаадаг болгож, `can_discard()` функц New, Open, Exit-д хамтдаа хэрэглэгдэнэ|
|A-6|Цонхны X товч хадгалаагүй өөрчлөлтийг шалгалгүй хаадаг байсан. Мөн `exit` нэртэй функц Python-ы built-in `exit`-ийг дарж бичиж байсан|`root.protocol("WM_DELETE_WINDOW", exit_app)` нэмж, функцийн нэрийг `exit_app` болгосон|
|A-7|UTF-8 биш файл нээхэд console дээр traceback гарч, програм мэдээлэлгүй алдаа өгдөг байсан|Файлыг `try/except (UnicodeDecodeError, OSError)`-д бүтнээр нь уншиж, амжилттай болсны дараа л текст талбарыг солидог болгосон. Алдаа гарвал `messagebox.showerror` харуулна|
|A-8|Хадгалах үед алдаа гарвал хуучин файл эвдрэх эрсдэлтэй, мөн алдаа гарсан ч төлөв (`is_changed`, зам) өөрчлөгдчихдөг байсан|`write_utf8` нь түр файлд бичээд `os.replace`-ээр сольдог болсон. Зам ба `is_changed`-ийг зөвхөн бичилт амжилттай болсны дараа шинэчилнэ|
|A-9|New File дараа өмнөх файлын зам үлдэж, Save өмнөх файлыг дарж бичих боломжтой байсан; гарчиг, доод мөрийн тоо шинэчлэгддэггүй байсан|`new_file` дотор `current_file_path = ""`, `update_title()`, `update_footer()` нэмсэн. Undo түүхийг `edit_reset()`-ээр цэвэрлэсэн тул Ctrl+Z өмнөх файлыг буцааж өгөхгүй|

## 6. Дүгнэлт

Энэ лабораторын ажлаар `tkinter` дээр File цэс, `Text` талбар, төлөвийн мөр бүхий текст засварлагчийг хийв. Програм нь UTF-8 файл нээх, хадгалах, Save As хийх, гарчигт `*`-ээр өөрчлөлтийг илтгэх, Ctrl+N / O / S / Shift+S товчлолоор ажиллах боломжтой болсон. `fileddialog` window болон `Menu` widget-г ашиглаж сурсан. 
