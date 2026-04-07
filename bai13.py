import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Tính điểm trung bình học phần
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# Groupby và thống kê các chỉ số tổng hợp
grouped = df.groupby("Lop").agg(
    SoLuong=("MaSV", "count"),  # Số sinh viên trong từng lớp
    DiemTB_Tong=("DiemTB", "sum"),  # Tổng điểm trung bình
    DiemTB_Mean=("DiemTB", "mean"),  # Trung bình điểm
    DiemTB_Min=("DiemTB", "min"),  # Điểm thấp nhất
    DiemTB_Max=("DiemTB", "max")  # Điểm cao nhất
).reset_index()

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 13")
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

# Hiển thị bảng thống kê tổng hợp
tao_bang(root, "THONG KE TONG HOP THEO LOP", grouped, 5)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Su dung groupby() de nhóm dữ liệu theo lớp và tính các chỉ số thống kê:
- Số lượng sinh viên trong từng lớp
- Tổng điểm trung bình của lớp
- Điểm trung bình, điểm thấp nhất và điểm cao nhất trong lớp.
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