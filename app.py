import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Dữ liệu 10 sinh viên từ đoạn code của bạn
nguoi1  = ["Hoa",   8, 9, 5]
nguoi2  = ["Hung",  5, 7, 3]
nguoi3  = ["Hanh",  9, 9, 8]
nguoi4  = ["Ha",    7, 8, 4]
nguoi5  = ["Huy",   6, 7, 9]
nguoi6  = ["Tien",  9, 8, 9]
nguoi7  = ["Tuyen", 5, 7, 9]
nguoi8  = ["Thanh", 8, 6, 8]
nguoi9  = ["Tung",  7, 7, 5]
nguoi10 = ["Tuan",  9, 6, 8]

ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]

# Hàm tính điểm tổng kết và xếp loại
def tinhtongket(nguoi):
    chuyencan = nguoi[1]
    giuaky = nguoi[2]
    cuoiky = nguoi[3]
    return round(0.2 * chuyencan + 0.3 * giuaky + 0.5 * cuoiky, 2)

def xeploai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

rows = []
for sv in ds:
    tk = tinhtongket(sv)
    xl = xeploai(tk)
    rows.append({
        "Họ tên": sv[0],
        "Chuyên cần": sv[1],
        "Giữa kỳ": sv[2],
        "Cuối kỳ": sv[3],
        "Tổng kết": tk,
        "Xếp loại": xl
    })

df = pd.DataFrame(rows)

# 3. Hiển thị bảng điểm 10 sinh viên
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Thống kê lớp học
st.subheader("Thống kê lớp học")
tongketds = df["Tổng kết"].tolist()
diem_tb = round(sum(tongketds) / len(tongketds), 2)
diem_max = max(tongketds)
diem_min = min(tongketds)
sv_max = ds[tongketds.index(diem_max)][0]
sv_min = ds[tongketds.index(diem_min)][0]
so_sv_dat = sum(1 for tk in tongketds if tk >= 5.0)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{sv_max} ({diem_max})")
col3.metric("Thấp nhất", f"{sv_min} ({diem_min})")
col4.metric("Số SV đạt (>= 5)", f"{so_sv_dat}/{len(ds)}")

# 5. Selectbox chọn sinh viên
st.subheader("Tra cứu điểm từng sinh viên")
chon_sv = st.selectbox("Chọn sinh viên:", df["Họ tên"])
thong_tin = df[df["Họ tên"] == chon_sv].iloc[0]

st.write(f"- **Chuyên cần:** {thong_tin['Chuyên cần']}")
st.write(f"- **Giữa kỳ:** {thong_tin['Giữa kỳ']}")
st.write(f"- **Cuối kỳ:** {thong_tin['Cuối kỳ']}")
st.write(f"- **Điểm tổng kết:** {thong_tin['Tổng kết']}")
st.write(f"- **Xếp loại:** {thong_tin['Xếp loại']}")

# 6. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df["Họ tên"], df["Tổng kết"], color="#4da3ff")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontweight="bold")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
st.pyplot(fig)

# 7. Chân trang: Họ tên và MSSV cỡ chữ nhỏ
st.markdown("---")
st.caption("Người tạo ứng dụng: Huỳnh Ngọc Bảo Anh | MSSV: [082308009439]")
