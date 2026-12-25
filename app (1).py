
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 2. TẠO DỮ LIỆU 10 SINH VIÊN
data = {
    'Ho_ten': ['Nguyễn Văn An', 'Trần Minh Bình',
           'Lê Ngọc Chi', 'Phạm Quốc Dũng',
           'Hoàng Thu Hà', 'Võ Thanh Lan',
           'Đặng Hoàng Minh', 'Bùi Đức Nam',
           'Đỗ Gia Phúc', 'Nguyễn Thảo Trang'], 
   
    'Chuyen_can': [9.0, 8.5, 9.5, 7.0, 8.0,
                   9.0, 8.5, 7.5, 9.0, 10.0],

    'Giua_ky': [8.0, 8.5, 7.0, 7.5, 8.0,
                6.5, 9.0, 8.0, 7.5, 9.0],

    'Cuoi_ky': [8.5, 9.0, 8.0, 8.0, 7.5,
                7.0, 9.5, 8.5, 8.0, 9.5]
}

df = pd.DataFrame(data)

# 3. TÍNH ĐIỂM TỔNG KẾT
df['Tong_ket'] = (
    0.2 * df['Chuyen_can']
    + 0.3 * df['Giua_ky']
    + 0.5 * df['Cuoi_ky']
).round(2)

# 4. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# 5. TIÊU ĐỀ WEB APP
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.write("Ứng dụng quản lý và thống kê kết quả học tập của sinh viên.")

# 6. HIỂN THỊ BẢNG ĐIỂM
st.subheader("1. Bảng điểm của 10 sinh viên")

bang_diem = df.rename(columns={
    'Ho_ten': 'Họ tên',
    'Chuyen_can': 'Chuyên cần',
    'Giua_ky': 'Giữa kỳ',
    'Cuoi_ky': 'Cuối kỳ',
    'Tong_ket': 'Tổng kết',
    'Xep_loai': 'Xếp loại'
})

st.dataframe(bang_diem, use_container_width=True)

# 7. THỐNG KÊ KẾT QUẢ
st.subheader("2. Thống kê kết quả học tập")

diem_tb = df['Tong_ket'].mean()
diem_max = df['Tong_ket'].max()
diem_min = df['Tong_ket'].min()
so_sv_dat = (df['Tong_ket'] >= 5).sum()

sv_max = df[df['Tong_ket'] == diem_max]
sv_min = df[df['Tong_ket'] == diem_min]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_tb:.3f}")
col2.metric("Điểm cao nhất", f"{diem_max:.2f}")
col3.metric("Điểm thấp nhất", f"{diem_min:.2f}")
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write("**Sinh viên có điểm cao nhất:**")
st.dataframe(sv_max[['Ho_ten', 'Tong_ket']])

st.write("**Sinh viên có điểm thấp nhất:**")
st.dataframe(sv_min[['Ho_ten', 'Tong_ket']])

# 8. DANH SÁCH CHỌN SINH VIÊN
st.subheader("3. Tra cứu thông tin sinh viên")

ten_chon = st.selectbox(
    "Chọn sinh viên:",
    df['Ho_ten']
)

sv = df[df['Ho_ten'] == ten_chon].iloc[0]

st.write("**Kết quả học tập của:", ten_chon)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
c4.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", sv['Xep_loai'])

# 9. BIỂU ĐỒ ĐIỂM TỔNG KẾT
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df['Ho_ten'], df['Tong_ket'])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

ax.grid(axis='y', linestyle='--', alpha=0.4)

plt.xticks(rotation=30)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 10. THÔNG TIN NGƯỜI TẠO ỨNG DỤNG
st.markdown("---")

st.caption(
    "Người tạo ứng dụng: Phan Thi Thanh Xuan | MSSV: 051308008707"
)
