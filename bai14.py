import pandas as pd
import tkinter as tk
from tkinter import ttk

# Dữ liệu khách hàng và chi tiêu
data = {
    "MaKH": ["KH01", "KH02", "KH03", "KH04", "KH05"],
    "TenKH": ["Nguyen Thi Lan", "Tran Minh Khoa", "Le Thi Mai", "Pham Duy An", "Hoang Minh Son"],
    "TongChiTieu": [25000000, 12000000, 8000000, 4000000, 15000000],
}

# Chuyển thành DataFrame
df_kh = pd.DataFrame(data)

# Hàm phân loại khách hàng theo tổng chi tiêu
def xep_loai_kh(tong_chi_tieu):
    if tong_chi_tieu >= 20000000:
        return "VIP"
    elif tong_chi_tieu >= 10000000:
        return "Than thiet"
    elif tong_chi_tieu >= 5000000:
        return "Tiem nang"
    else:
        return "Thuong"

# Tạo cột XepLoaiKH
df_kh["XepLoaiKH"] = df_kh["TongChiTieu"].apply(xep_loai_kh)

# Tính tổng doanh thu và số lượng khách hàng theo xếp loại
summary = df_kh.groupby("XepLoaiKH").agg(
    SoLuongKH=("MaKH", "count"),  # Số lượng khách hàng trong mỗi nhóm
    TongDoanhThu=("TongChiTieu", "sum")  # Tổng doanh thu trong mỗi nhóm
).reset_index()

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 14")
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

# Hiển thị bảng thống kê khách hàng
tao_bang(root, "THONG KE SINH VIEN THEO XEP LOAI KHACH HANG", summary, 5)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Su dung groupby() và agg() để nhóm khách hàng theo xếp loại và tính toán thống kê:
- So luong khach hang trong moi nhom
- Tong doanh thu cua moi nhom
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