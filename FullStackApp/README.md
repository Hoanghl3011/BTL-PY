# FullStackApp

## Cấu trúc thư mục
- `backend/`: Chứa mã nguồn Python (FastAPI)
- `frontend/`: Chứa mã nguồn ReactJS

## Hướng dẫn chạy

### Backend (FastAPI)
1. Cài đặt Python 3.11 và tạo virtual environment (nếu chưa có)
2. Cài đặt các package:
   ```sh
   pip install -r requirements.txt
   ```
3. Chạy server:
   ```sh
   uvicorn main:app --reload
   ```

### Frontend (ReactJS)
1. Cài đặt Node.js và npm
2. Cài đặt package:
   ```sh
   npm install
   ```
3. Chạy ứng dụng:
   ```sh
   npm start
   ```

### Kết nối
- Frontend sẽ gọi API từ backend qua các endpoint FastAPI (mặc định: http://localhost:8000)
- Đảm bảo sửa các URL API trong frontend nếu cần thiết để trỏ về đúng backend.
