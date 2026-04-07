import pandas as pd
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt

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

# Biểu đồ phân phối điểm trung bình
def plot_diem_phan_phoi():
    plt.figure(figsize=(10,6))
    df["DiemTB"].plot(kind="hist", bins=10, color="skyblue", edgecolor="black")
    plt.title("Phan Phoi Diem Trung Binh Cua Sinh Vien")
    plt.xlabel("Diem Trung Binh")
    plt.ylabel("So Luong Sinh Vien")
    plt.grid(True)
    plt.show()

# Biểu đồ doanh thu theo xếp loại khách hàng
def plot_doanh_thu_theo_xep_loai():
    # Dữ liệu khách hàng mẫu
    data = {
        "MaKH": ["KH01", "KH02", "KH03", "KH04", "KH05"],
        "TenKH": ["Nguyen Thi Lan", "Tran Minh Khoa", "Le Thi Mai", "Pham Duy An", "Hoang Minh Son"],
        "TongChiTieu": [25000000, 12000000, 8000000, 4000000, 15000000],
    }

    # Chuyển thành DataFrame
    df_kh = pd.DataFrame(data)

    # Phân loại khách hàng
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

    # Vẽ biểu đồ doanh thu theo xếp loại
    plt.figure(figsize=(10,6))
    df_kh.groupby("XepLoaiKH")["TongChiTieu"].sum().plot(kind="bar", color=["#4CAF50", "#FF9800", "#2196F3", "#F44336"])
    plt.title("Doanh Thu Theo Xep Loai Khach Hang")
    plt.xlabel("Xep Loai Khach Hang")
    plt.ylabel("Tong Chi Tieu (VND)")
    plt.xticks(rotation=0)
    plt.show()

# Tạo cửa sổ
root = tk.Tk()
root.title("Lab 7 - Bai 16")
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

# Hiển thị bảng thống kê
tao_bang(root, "THONG KE SINH VIEN THEO XEP LOAI", df, 5)

# Khung giải thích
frame_info = tk.Frame(root, bd=2, relief="groove", padx=10, pady=8)
frame_info.pack(fill="x", padx=10, pady=10)

giai_thich = """Bai 16 su dung matplotlib de ve bieu do thong ke cho:
1. Phan phoi diem trung binh cua sinh vien.
2. Doanh thu cua khach hang theo xep loai.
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

# Button để gọi các biểu đồ
btn_plot_diem = tk.Button(root, text="Vẽ biểu đồ phân phối điểm", command=plot_diem_phan_phoi)
btn_plot_diem.pack(pady=10)

btn_plot_doanhthu = tk.Button(root, text="Vẽ biểu đồ doanh thu theo xếp loại", command=plot_doanh_thu_theo_xep_loai)
btn_plot_doanhthu.pack(pady=10)

root.mainloop()