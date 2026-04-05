import streamlit as st
st.title("Công cụ tính độ lọc cầu thận eGFR")
st.header("eGFR Calculator")

creatinine = st.number_input("Creatinine (mg/dL)", min_value=0.0)
age = st.number_input("Tuổi", min_value=0)
gender = st.selectbox("Giới tính", ["Nữ", "Nam"])

def calculate_egfr(creatinine, age, gender):
    if gender == "Nữ":
        k = 0.7
        a = -0.329
        constant = 144
    else:
        k = 0.9
        a = -0.411
        constant = 141
    egfr = constant * (min(creatinine/k, 1) ** a) * (max(creatinine/k, 1) ** -1.209) * (0.993 ** age)
    return egfr
if st.button("Tính eGFR"):
    if creatinine > 0 and age > 0:
        egfr = calculate_egfr(creatinine, age, gender)
        st.write(f"eGFR của bạn là: {egfr:.2f} mL/phút/1.73m²")

        # Phân loại
        if egfr >= 90:
            st.write("Chức năng thận bình thường")
        elif egfr >= 60:
            st.write("Giảm nhẹ chức năng thận")
        elif egfr >= 30:
            st.write("Giảm trung bình chức năng thận")
        elif egfr >= 15:
            st.write("Giảm nặng chức năng thận")
        else:
            st.write("Suy thận giai đoạn cuối")
    else:
        st.warning("Vui lòng nhập đầy đủ thông tin")
st.caption("Công cụ chỉ mang tính tham khảo, không thay thế tư vấn y khoa.")
