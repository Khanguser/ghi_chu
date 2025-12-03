from guizero import App, Box, TextBox, Text, ListBox, PushButton

def doc_file():
    try:
        with open("todo.txt", "r", encoding="utf-8") as file:
            for line in file:
                list_box.append(line.strip())
    except FileNotFoundError:
        pass

def ghi_file():
    with open("todo.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(list_box.items))

def add_job():
    noi_dung = input_ten.value
    if not noi_dung:
        app.info("Lỗi", "Vui lòng nhập nội dung")
        return
    list_box.append(noi_dung)
    input_ten.clear()
    ghi_file()

def delete_job():
    if list_box.value:
        list_box.remove(list_box.value)
        ghi_file()

app = App(title="Todo App", width=700, height=500)
khung_tren = Box(app, align="top", width="fill")
khung_dieu_khien = Box(khung_tren, align="top")
Text(khung_dieu_khien, text="Công việc:", align="left")
input_ten = TextBox(khung_dieu_khien, text="", width=30, align="left")

khung_nut_bam = Box(khung_dieu_khien, align="left", layout="auto")
add_button = PushButton(khung_nut_bam, text="Add", command=add_job, width=6)
delete_button = PushButton(khung_nut_bam, text="Delete", command=delete_job, width=6)

list_box = ListBox(app, items=[], scrollbar=True, width="fill", height="fill")

doc_file()
app.display()