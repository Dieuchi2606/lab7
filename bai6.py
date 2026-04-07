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

# Thống kê mô tả
diem_trung_binh = df["DiemTB"].mean()
diem_lon_nhat = df["DiemTB"].max()
diem_nho_nhat = df["DiemTB"].min()
do_lech_chuan = df["DiemTB"].std()

# Tạo bảng thống kê mô tả
df_thong_ke = pd.DataFrame({
    "ChiSo": ["Trung binh", "Lon nhat", "Nho nhat", "Do lech chuan"],
    "GiaTri": [
        round(diem_trung_binh, 2),
        round(diem_lon_nhat, 2),
        round(diem_nho_nhat, 2),
        round(do_lech_chuan, 2)
    ]
})

# Tạo bảng Xếp loại
df_ketqua = df[["MaSV", "HoTen", "DiemQT", "DiemGK", "DiemCK", "DiemTB", "XepLoai"]]

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 6")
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

# Tabs cho Bài 6
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# Tab 1: Bảng kết quả Xếp loại
def tao_tab_bang(tieu_de_tab, tieu_de_lon, data):
    tab = tk.Frame(notebook)
    notebook.add(tab, text=tieu_de_tab)

    label = tk.Label(tab, text=tieu_de_lon, font=("Arial", 16, "bold"))
    label.pack(pady=10)

    frame = tk.Frame(tab)
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    cot = list(data.columns)

    tree = ttk.Treeview(frame, columns=cot, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    scroll_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scroll_y.pack(side="right", fill="y")

    scroll_x = ttk.Scrollbar(tab, orient="horizontal", command=tree.xview)
    scroll_x.pack(fill="x", padx=10)

    tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    for c in cot:
        tree.heading(c, text=c)
        tree.column(c, width=220, anchor="center")

    for _, row in data.iterrows():
        tree.insert("", tk.END, values=list(row))

# Hiển thị 2 tab
tao_tab_bang("Xep Loai", "BANG XEP LOAI", df_ketqua)
tao_tab_bang("Thong Ke", "THONG KE MO TA COT DIEMTB", df_thong_ke)

# Khung giải thích
tab_info = tk.Frame(notebook)
notebook.add(tab_info, text="Giai Thich")

tk.Label(tab_info, text="GIAI THICH", font=("Arial", 16, "bold"), fg="blue").pack(anchor="w", padx=15, pady=10)

noi_dung = """Bai 6 su dung value_counts() de thong ke tan suat du lieu.

Noi dung thong ke:
- So luong sinh vien theo gioi tinh
- So luong sinh vien theo lop
- So luong sinh vien theo chuyen nganh
- So luong sinh vien theo xep loai A, B, C, D, F

Bang XepLoai da duoc ep hien day du A, B, C, D, F.
Neu nhom nao khong co sinh vien, so luong se la 0.
"""

tk.Label(
    tab_info,
    text=noi_dung,
    font=("Arial", 12),
    justify="left",
    anchor="w",
    wraplength=1200
).pack(anchor="w", padx=15, pady=5)

root.mainloop()