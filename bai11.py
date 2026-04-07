import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Tạo bảng chéo theo lớp và giới tính
bang_cheo = pd.crosstab(df["Lop"], df["GioiTinh"]).reset_index()

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 11")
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

# Hiển thị bảng chéo
tao_bang(root, "BANG CHEO THEO LOP VA GIOI TINH", bang_cheo)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Su dung pd.crosstab() de thong ke so luong sinh vien theo 2 tieu chi:
- Hang: Lop
- Cot: GioiTinh

Bang ket qua cho biet moi lop co bao nhieu sinh vien Nam va bao nhieu sinh vien Nu.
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