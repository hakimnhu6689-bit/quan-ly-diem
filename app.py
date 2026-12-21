import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo DataFrame
data = {
    'Ho_va_ten': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyen_can': [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 8.5, 7.0, 8.0, 9.5],
    'Giua_ky': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    'Cuoi_ky': [7.8, 8.2, 6.2, 9.2, 7.2, 5.8, 8.6, 7.0, 7.2, 9.5]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df['Tong_ket'] = (0.2 * df['Chuyen_can'] + 0.3 * df['Giua_ky'] + 0.5 * df['Cuoi_ky']).round(2)

# 3. Xếp loại sinh viên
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

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(
    df.rename(columns={
        'Ho_va_ten': 'Họ và tên',
        'Chuyen_can': 'Chuyên cần',
        'Giua_ky': 'Giữa kỳ',
        'Cuoi_ky': 'Cuối kỳ',
        'Tong_ket': 'Tổng kết',
        'Xep_loai': 'Xếp loại'
    }),
    use_container_width=True,
    hide_index=True
)

# 4. Thống kê
st.subheader("2. Thống kê chung")
diem_tb = df['Tong_ket'].mean()
sv_cao_nhat = df.loc[df['Tong_ket'].idxmax()]
sv_thap_nhat = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5.0).sum()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Điểm TB lớp", f"{diem_tb:.2f}")
with col2:
    st.metric("Điểm cao nhất", f"{sv_cao_nhat['Tong_ket']:.2f}", f"{sv_cao_nhat['Ho_va_ten']}")
with col3:
    st.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tong_ket']:.2f}", f"{sv_thap_nhat['Ho_va_ten']}")
with col4:
    st.metric("Số SV đạt (>= 5.0)", f"{so_sv_dat}/{len(df)}")

# Danh sách xổ xuống (Selectbox) chọn sinh viên
st.subheader("3. Tra cứu điểm sinh viên")
selected_sv = st.selectbox("Chọn sinh viên:", df['Ho_va_ten'].tolist())
sv_info = df[df['Ho_va_ten'] == selected_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.info(f"**Chuyên cần:** {sv_info['Chuyen_can']}")
c2.info(f"**Giữa kỳ:** {sv_info['Giua_ky']}")
c3.info(f"**Cuối kỳ:** {sv_info['Cuoi_ky']}")
c4.success(f"**Tổng kết:** {sv_info['Tong_ket']:.2f}")
c5.warning(f"**Xếp loại:** {sv_info['Xep_loai']}")

# 5. Biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(df['Ho_va_ten'], df['Tong_ket'], color='#5D9CEC', height=0.65)
ax.set_xlabel('Điểm tổng kết', fontsize=11)
ax.set_ylabel('Sinh viên', fontsize=11)
ax.set_title('BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN', fontsize=13, fontweight='bold')
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.5)
for bar in bars:
    width = bar.get_width()
    ax.text(width + 0.1, bar.get_y() + bar.get_height()/2, f'{width:.2f}', va='center', fontsize=9)
st.pyplot(fig)

# Thông tin người tạo ứng dụng ở cuối trang (chữ nhỏ)
st.markdown("---")
st.markdown(
    "<p style='text-align: center; font-size: 12px; color: gray;'>"
    "Người tạo ứng dụng: <b>Hà Kim Như</b> | STT: 33 | MSSV: 082308014333 "
    "</p>",
    unsafe_allow_html=True
)
