import pandas as pd
import tkinter as tk
from tkinter import ttk

# Tạo dữ liệu mẫu cho doanh thu
data = {
    "MaHD": ["HD01", "HD02", "HD03", "HD04", "HD05"],
    "NhanVien": ["Nguyen Anh", "Tran Binh", "Le Lan", "Pham Dung", "Hoang Minh"],
    "SoLuong": [10, 20, 15, 8, 5],
    "DonGia": [100000, 150000, 120000, 180000, 200000],
}

# Chuyển thành DataFrame
df_doanhthu = pd.DataFrame(data)

# Tính tổng doanh thu cho mỗi nhân viên
df_doanhthu["DoanhThu"] = df_doanhthu["SoLuong"] * df_doanhthu["DonGia"]

# Sắp xếp theo doanh thu giảm dần
df_doanhthu = df_doanhthu.sort_values(by="DoanhThu", ascending=False)

# Tổng doanh thu toàn bộ
tong_doanhthu = df_doanhthu["DoanhThu"].sum()

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 10")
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

# Hiển thị bảng doanh thu theo nhân viên
tao_bang(root, "DOANH THU THEO NHAN VIEN", df_doanhthu, 5)

# Hiển thị tổng doanh thu
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = f"""Tong doanh thu: {tong_doanhthu:,} VND
(Doanh thu = SoLuong * DonGia)

Danh sach doanh thu theo nhan vien duoc tinh toan tu cac hoa don."""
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