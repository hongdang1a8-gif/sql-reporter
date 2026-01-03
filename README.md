# 📊 SQL Server Reporting App

Ứng dụng báo cáo dữ liệu đơn giản sử dụng Python và Streamlit.

## 🚀 Cài đặt môi trường

### 1. Cài đặt Python
Nếu chưa có Python, hãy tải về và cài đặt tại [python.org](https://www.python.org/downloads/). (Nhớ tick chọn "Add Python to PATH" khi cài đặt).

### 2. Cài đặt thư viện
Mở Command Prompt (hoặc Terminal) tại thư mục dự án và chạy:

```bash
py -m pip install -r requirements.txt
```

### 3. Cấu hình Database
1.  Đổi tên file **`.env.example`** thành **`.env`**.
2.  Mở file `.env` bằng Notepad và điền thông tin kết nối SQL Server của bạn:

```env
DB_SERVER=WIN-SERVER-2019  (Tên máy chủ hoặc IP)
DB_DATABASE=TenDatabase    (Tên cơ sở dữ liệu)
DB_USERNAME=sa             (Tài khoản đăng nhập)
DB_PASSWORD=mat_khau       (Mật khẩu)
```

## ▶️ Chạy ứng dụng

Tại Command Prompt, chạy lệnh:

```bash
py -m streamlit run app.py
```

Trình duyệt sẽ tự động mở lên địa chỉ `http://localhost:8501`.

## 🛠️ Sử dụng
1.  Nhập câu truy vấn SQL vào ô trống (Ví dụ: `SELECT * FROM KhachHang`).
2.  Nhấn nút **🚀 Chạy Báo Cáo**.
3.  Xem kết quả và tải về file CSV hoặc xem biểu đồ.
