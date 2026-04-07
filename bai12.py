import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Tính điểm trung bình học phần
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# Hàm xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "A"
    elif diem >= 7.0:
        return "B"
    elif diem >= 5.5:
        return "C"
    elif diem >= 4.0:
        return "D"
    else:
        return "F"

# Tạo cột XepLoai
df["XepLoai"] = df["DiemTB"].apply(xep_loai)

# Tạo pivot table
pivot_table = pd.pivot_table(
    df,
    values="MaSV",  # Dùng MaSV để tính số lượng sinh viên
    index="ChuyenNganh",  # Dòng = Chuyên ngành
    columns="XepLoai",  # Cột = Xếp loại
    aggfunc="count",  # Tính tổng số sinh viên trong mỗi nhóm
    fill_value=0  # Nếu không có sinh viên trong nhóm, điền 0
)

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 12")
root.state("zoomed")

# Hàm tạo bảng
def tao_bang(parent, title, data):
    tk.Label(parent, text=title, font=("Arial", 14, "bold")).pack(pady=10)

    frame = tk.Frame(parent)
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    cot = list(data.columns)
    tree = ttk.Treeview(frame, columns=cot, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    scroll_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scroll_y.pack(side="right", fill="y")

    scroll_x = ttk.Scrollbar(parent, orient="horizontal", command=tree.xview)
    scroll_x.pack(fill="x", padx=10)

    tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    for c in cot:
        tree.heading(c, text=c)
        tree.column(c, width=180, anchor="center")

    for _, row in data.iterrows():
        tree.insert("", tk.END, values=list(row))

# Hiển thị pivot table
tao_bang(root, "PHAN TICH SINH VIEN THEO CHUYEN NGANH VA XEP LOAI", pivot_table)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Su dung pivot_table() để tạo bảng chéo, nhóm sinh viên theo chuyên ngành và xếp loại.
Sử dụng 'count' trong aggfunc để đếm số lượng sinh viên trong mỗi nhóm xếp loại theo chuyên ngành.
"""
tk.Label(frame_info, text="GIAI THICH", font=("Arial", 13, "bold"), fg="blue").pack(anchor="w")
tk.Label(
    frame_info,
    text=giai_thich,
    font=("Arial", 11),
    justify="left",
    anchor="w",
    wraplength=1200
).pack(anchor="w")

root.mainloop()