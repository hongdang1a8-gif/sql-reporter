import streamlit as st
import pandas as pd
from db_connection import get_connection

# Set page configuration
st.set_page_config(
    page_title="SQL Reporter",
    page_icon="📊",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">📊 Ứng Dụng Báo Cáo SQL Server</div>', unsafe_allow_html=True)

# Sidebar for connection status and info
with st.sidebar:
    st.header("🔌 Kết Nối Database")
    
    try:
        conn = get_connection()
        if conn:
            st.success("Đã kết nối thành công!")
        else:
            st.error("Kết nối thất bại. Vui lòng kiểm tra file .env")
    except Exception as e:
        st.error(f"Lỗi: {e}")

    st.markdown("---")
    st.markdown("### 📝 Hướng dẫn")
    st.markdown("1. Nhập câu lệnh SQL vào ô bên phải.")
    st.markdown("2. Nhấn Ctrl + Enter để chạy.")
    st.markdown("3. Xem kết quả và tải xuống nếu cần.")

# Main area
col1, col2 = st.columns([2, 1])

default_query = "SELECT * FROM TenBangCuaBan"

with col1:
    st.subheader("Truy Vấn Dữ Liệu")
    query = st.text_area("Nhập câu lệnh SQL tại đây:", value=default_query, height=150)
    
    run_button = st.button("🚀 Chạy Báo Cáo", type="primary")

if run_button or query:
    if conn:
        try:
            # Execute query
            df = pd.read_sql(query, conn)
            
            # Display results
            st.markdown(f"### 📋 Kết quả ({len(df)} dòng)")
            st.dataframe(df, use_container_width=True)
            
            # Download button
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "📥 Tải xuống CSV",
                csv,
                "bao_cao.csv",
                "text/csv",
                key='download-csv'
            )
            
            # Simple Charting Options if data is numeric
            numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
            if len(numeric_cols) > 0:
                st.markdown("---")
                st.subheader("📈 Biểu Đồ Nhanh")
                chart_type = st.selectbox("Chọn loại biểu đồ", ["Bar Chart", "Line Chart", "Area Chart"])
                
                chart_col = st.selectbox("Chọn cột dữ liệu", numeric_cols)
                
                if chart_type == "Bar Chart":
                    st.bar_chart(df[chart_col])
                elif chart_type == "Line Chart":
                    st.line_chart(df[chart_col])
                elif chart_type == "Area Chart":
                    st.area_chart(df[chart_col])
                    
        except Exception as e:
            st.error(f"Lỗi khi chạy truy vấn: {e}")
    else:
        st.warning("Vui lòng kiểm tra kết nối Database trước khi chạy truy vấn.")
