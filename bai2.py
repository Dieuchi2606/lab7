import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Tính điểm trung bình học phần
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# Chỉ lấy các cột cần hiển thị
df_ketqua = df[["MaSV", "HoTen", "DiemQT", "DiemGK", "DiemCK", "DiemTB"]]

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 2")
root.state("zoomed")

# Hàm tạo bảng
def tao_bang(parent, data, chieu_cao):
    frame = tk.Frame(parent)
    frame.pack(fill="x", padx=10, pady=5)

    cot = list(data.columns)
    tree = ttk.Treeview(frame, columns=cot, show="headings", height=chieu_cao)

    scroll_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scroll_x = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)

    tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    for c in cot:
        tree.heading(c, text=c)
        tree.column(c, width=140, anchor="center")

    for _, row in data.iterrows():
        tree.insert("", tk.END, values=list(row))

    tree.grid(row=0, column=0, sticky="nsew")
    scroll_y.grid(row=0, column=1, sticky="ns")
    scroll_x.grid(row=1, column=0, sticky="ew")
    frame.grid_columnconfigure(0, weight=1)

# Bảng dữ liệu sau khi tính DiemTB
tk.Label(root, text="BANG DIEM SAU KHI TINH DIEMTB", font=("Arial", 14, "bold")).pack(pady=8)
tao_bang(root, df_ketqua, 10)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Cong thuc tinh DiemTB:
DiemTB = 0.2 * DiemQT + 0.3 * DiemGK + 0.5 * DiemCK

Y nghia:
- DiemQT chiem 20%
- DiemGK chiem 30%
- DiemCK chiem 50%
"""

tk.Label(frame_info, text="GIAI THICH", font=("Arial", 13, "bold"), fg="blue").pack(anchor="w")
tk.Label(
    frame_info,
    text=giai_thich,
    font=("Arial", 11),
    justify="left",
    anchor="w"
).pack(anchor="w")

root.mainloop()