import pandas as pd
import tkinter as tk
from tkinter import ttk

# Đọc file CSV
df = pd.read_csv("diem_sinhvien.csv")

# Tạo dữ liệu mẫu cho khách hàng và chi tiêu của họ
data = {
    "MaKH": ["KH01", "KH02", "KH03", "KH04", "KH05"],
    "TenKH": ["Nguyen Thi Lan", "Tran Minh Khoa", "Le Thi Mai", "Pham Duy An", "Hoang Minh Son"],
    "TongChiTieu": [25000000, 12000000, 8000000, 4000000, 15000000],
}

# Chuyển thành DataFrame
df_kh = pd.DataFrame(data)

# Hàm phân loại khách hàng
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

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 9")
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

# Hiển thị bảng phân loại khách hàng
tao_bang(root, "PHAN LOAI KHACH HANG", df_kh, 5)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Su dung ham xep loai_kh() de phân loại khách hàng dựa trên tổng chi tiêu.
Cac nhom:
- VIP: Tong chi tieu >= 20,000,000
- Than thiet: Tong chi tieu >= 10,000,000
- Tiem nang: Tong chi tieu >= 5,000,000
- Thuong: Tong chi tieu < 5,000,000
"""

tk.Label(frame_info, text="GIAI THICH", font=("Arial", 13, "bold"), fg="blue").pack(anchor="w")
tk.Label(
    frame_info,
    text=giai_thich,
    font=("Arial", 11),
    justify="left",
    anchor="w",
    wraplength=1200  # Điều chỉnh chiều rộng để không bị mất dòng
).pack(anchor="w")

root.mainloop()