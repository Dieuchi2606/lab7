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

# Nhóm dữ liệu theo lớp và tính tổng điểm
grouped_by_lop = df.groupby("Lop").agg(
    SoLuong=("MaSV", "count"),
    TongDiem=("DiemTB", "sum")
).reset_index()

# Nhóm dữ liệu theo xếp loại và tính tổng điểm
grouped_by_xl = df.groupby("XepLoai").agg(
    SoLuong=("MaSV", "count"),
    TongDiem=("DiemTB", "sum")
).reset_index()

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 7")
root.state("zoomed")

# Hàm tạo bảng
def tao_bang(parent, title, data, chieu_cao):
    tk.Label(parent, text=title, font=("Arial", 13, "bold")).pack(pady=5)

    frame = tk.Frame(parent)
    frame.pack(fill="both", expand=True, padx=10, pady=5)

    cot = list(data.columns)
    tree = ttk.Treeview(frame, columns=cot, show="headings", height=chieu_cao)

    scroll_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scroll_x = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)

    tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    for c in cot:
        tree.heading(c, text=c)
        tree.column(c, width=220, anchor="center")

    for _, row in data.iterrows():
        tree.insert("", tk.END, values=list(row))

    tree.grid(row=0, column=0, sticky="nsew")
    scroll_y.grid(row=0, column=1, sticky="ns")
    scroll_x.grid(row=1, column=0, sticky="ew")
    frame.grid_columnconfigure(0, weight=1)

# Hiển thị bảng thống kê theo Lớp
tao_bang(root, "THONG KE THEO LOP", grouped_by_lop, 5)

# Hiển thị bảng thống kê theo Xếp Loại
tao_bang(root, "THONG KE THEO XEP LOAI", grouped_by_xl, 5)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Sử dụng groupby() để nhóm dữ liệu theo các tiêu chí, và agg() để tính toán tổng hoặc các thống kê khác.

Ví dụ:
- Nhóm theo Lớp: Tính tổng điểm của từng lớp và số lượng sinh viên.
- Nhóm theo Xếp loại: Tính tổng điểm của sinh viên theo từng xếp loại.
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