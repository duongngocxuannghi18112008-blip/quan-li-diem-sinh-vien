# QUAN LY DIEM SINH VIEN

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. TAO DU LIEU
data = {
    "Ho_ten": ["Ngoc", "Binh", "My", "Nhi", "Vy",
               "Phuong", "Minh", "Nam", "Phuc", "Trang"],

    "Chuyen_can": [8, 9, 7, 8, 9, 7, 8, 8, 9, 10],

    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 7, 8, 9],

    "Cuoi_ky": [8, 9, 7, 9, 8, 6, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 2. TINH DIEM TONG KET
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 3. XEP LOAI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. TIEU DE
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 5. HIEN THI BANG DIEM
st.subheader("Bảng điểm sinh viên")

st.dataframe(df, use_container_width=True)

# 6. THONG KE
st.subheader("Thống kê kết quả")

diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

st.write("Điểm trung bình:", round(diem_tb, 2))

st.write("Sinh viên cao nhất:",
         sv_cao["Ho_ten"], sv_cao["Tong_ket"])

st.write("Sinh viên thấp nhất:",
         sv_thap["Ho_ten"], sv_thap["Tong_ket"])

st.write("Số sinh viên đạt:", int(so_sv_dat))

# 7. CHON SINH VIEN
st.subheader("Tra cứu sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Chuyên cần:", sv["Chuyen_can"])
st.write("Giữa kỳ:", sv["Giua_ky"])
st.write("Cuối kỳ:", sv["Cuoi_ky"])
st.write("Tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 8. BIEU DO
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_title("Điểm tổng kết 10 sinh viên")
ax.set_xlim(0, 10)

st.pyplot(fig)

# 9. THONG TIN NGUOI TAO
st.markdown("---")

st.caption("Người tạo: Dương Ngọc Xuân Nghi")
st.caption("MSSV: 082308010565")
