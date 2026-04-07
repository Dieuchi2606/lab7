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

# Tính tỷ lệ và tổng cho các nhóm xếp loại
grouped = df.groupby("XepLoai").agg(
    SoLuong=("MaSV", "count"),  # Số lượng sinh viên trong từng nhóm
    TongDiem=("DiemTB", "sum")  # Tổng điểm của sinh viên trong từng nhóm
).reset_index()

# Tính tỷ lệ phần trăm của mỗi nhóm
total_students = df["MaSV"].count()
grouped["TyLe"] = (grouped["SoLuong"] / total_students) * 100

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 15")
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

# Hiển thị bảng thống kê
tao_bang(root, "THONG KE TINH TY LE VA TONG THEO XEP LOAI", grouped, 5)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Su dung groupby() và agg() để nhóm dữ liệu theo Xếp loại và tính tổng, tỷ lệ cho từng nhóm:
- Số lượng sinh viên trong từng nhóm xếp loại
- Tổng điểm trung bình của sinh viên trong từng nhóm
- Tỷ lệ phần trăm sinh viên trong từng nhóm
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