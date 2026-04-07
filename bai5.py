import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Tính điểm trung bình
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

# Thống kê
tk_gt = df["GioiTinh"].value_counts().reset_index()
tk_gt.columns = ["GioiTinh", "SoLuong"]

tk_lop = df["Lop"].value_counts().reset_index()
tk_lop.columns = ["Lop", "SoLuong"]

tk_cn = df["ChuyenNganh"].value_counts().reset_index()
tk_cn.columns = ["ChuyenNganh", "SoLuong"]

# Đảm bảo hiện đủ A, B, C, D, F
tk_xl = df["XepLoai"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0).reset_index()
tk_xl.columns = ["XepLoai", "SoLuong"]

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 5")
root.state("zoomed")

# Notebook tabs
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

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

# Tạo từng tab
tao_tab_bang("Gioi tinh", "THONG KE THEO GIOI TINH", tk_gt)
tao_tab_bang("Lop", "THONG KE THEO LOP", tk_lop)
tao_tab_bang("Chuyen nganh", "THONG KE THEO CHUYEN NGANH", tk_cn)
tao_tab_bang("Xep loai", "THONG KE THEO XEP LOAI", tk_xl)

# Tab giải thích
tab_info = tk.Frame(notebook)
notebook.add(tab_info, text="Giai thich")

tk.Label(tab_info, text="GIAI THICH", font=("Arial", 16, "bold"), fg="blue").pack(anchor="w", padx=15, pady=10)

noi_dung = """Bai 5 su dung value_counts() de thong ke tan suat du lieu.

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