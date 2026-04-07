import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Lấy dữ liệu cần hiển thị
df_head = df.head()
df_tail = df.tail()
df_describe = df.describe()

# Tạo nội dung thông tin dữ liệu
thong_tin = f"""So dong: {df.shape[0]}
So cot: {df.shape[1]}

Ten cac cot:
{", ".join(df.columns.tolist())}

Kieu du lieu:
{df.dtypes.to_string()}
"""

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 1")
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

# 5 dòng đầu
tk.Label(root, text="5 DONG DAU", font=("Arial", 14, "bold")).pack(pady=5)
tao_bang(root, df_head, 5)

# 5 dòng cuối
tk.Label(root, text="5 DONG CUOI", font=("Arial", 14, "bold")).pack(pady=5)
tao_bang(root, df_tail, 5)

# Thống kê mô tả
tk.Label(root, text="THONG KE MO TA CAC COT SO", font=("Arial", 14, "bold")).pack(pady=5)
tao_bang(root, df_describe.reset_index(), 8)

# Khung thông tin
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

tk.Label(frame_info, text="THONG TIN DU LIEU", font=("Arial", 13, "bold"), fg="blue").pack(anchor="w")
tk.Label(
    frame_info,
    text=thong_tin,
    font=("Arial", 11),
    justify="left",
    anchor="w",
    wraplength=1200
).pack(anchor="w")

root.mainloop()