import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Tính điểm trung bình học phần
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# Tính các chỉ số thống kê
diem_trung_binh = df["DiemTB"].mean()
diem_lon_nhat = df["DiemTB"].max()
diem_nho_nhat = df["DiemTB"].min()
do_lech_chuan = df["DiemTB"].std()

# Bảng kết quả thống kê
df_thong_ke = pd.DataFrame({
    "ChiSo": ["Trung binh", "Lon nhat", "Nho nhat", "Do lech chuan"],
    "GiaTri": [
        round(diem_trung_binh, 2),
        round(diem_lon_nhat, 2),
        round(diem_nho_nhat, 2),
        round(do_lech_chuan, 2)
    ]
})

# Bảng dữ liệu hiển thị
df_ketqua = df[["MaSV", "HoTen", "DiemQT", "DiemGK", "DiemCK", "DiemTB"]]

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 4")
root.state("zoomed")

# Hàm tạo bảng
def tao_bang(parent, title, data, chieu_cao):
    tk.Label(parent, text=title, font=("Arial", 14, "bold")).pack(pady=5)

    frame = tk.Frame(parent)
    frame.pack(fill="x", padx=10, pady=5)

    cot = list(data.columns)
    tree = ttk.Treeview(frame, columns=cot, show="headings", height=chieu_cao)

    scroll_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scroll_x = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)

    tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    for c in cot:
        tree.heading(c, text=c)
        tree.column(c, width=180, anchor="center")

    for _, row in data.iterrows():
        tree.insert("", tk.END, values=list(row))

    tree.grid(row=0, column=0, sticky="nsew")
    scroll_y.grid(row=0, column=1, sticky="ns")
    scroll_x.grid(row=1, column=0, sticky="ew")
    frame.grid_columnconfigure(0, weight=1)

# Bảng 1: dữ liệu có DiemTB
tao_bang(root, "BANG DIEM SAU KHI TINH DIEMTB", df_ketqua, 10)

# Bảng 2: thống kê mô tả
tao_bang(root, "THONG KE MO TA COT DIEMTB", df_thong_ke, 5)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = f"""Ket qua thong ke:
- Trung binh: {diem_trung_binh:.2f}
- Lon nhat: {diem_lon_nhat:.2f}
- Nho nhat: {diem_nho_nhat:.2f}
- Do lech chuan: {do_lech_chuan:.2f}

Y nghia:
- mean(): tinh gia tri trung binh
- max(): tim diem cao nhat
- min(): tim diem thap nhat
- std(): tinh do lech chuan
"""

tk.Label(frame_info, text="GIAI THICH", font=("Arial", 13, "bold"), fg="blue").pack(anchor="w")
tk.Label(
    frame_info,
    text=giai_thich,
    font=("Arial", 11),
    justify="left",
    anchor="w",
    wraplength=1000  # Điều chỉnh chiều rộng để không bị mất dòng
).pack(anchor="w")

root.mainloop()