# Demo Ứng dụng Web với Docker

Dự án này là minh chứng thực hành kỹ năng Container hóa ứng dụng cho môn Thực hành Nghề nghiệp.

## Yêu cầu hệ thống
* Đã cài đặt **Docker Desktop**.
* Đã cài đặt **Git**.

## Hướng dẫn chạy dự án

### Bước 0: Khởi động Docker
* Mở phần mềm **Docker Desktop** trên máy tính.
* Chờ cho đến khi trạng thái báo **"Engine Running"** (biểu tượng cá voi màu xanh lá cây).

### Bước 1: Tải mã nguồn
Mở Terminal và clone mã nguồn về máy:
`git clone https://github.com/Thien262005/Demo_App.git`
`cd Demo_App`

### Bước 2: Build Docker image
`docker build -t app-demo .`

### Bước 3: Khởi chạy Container
`docker run -d -p 5000:5000 app-demo`

### Bước 4: Kiểm tra kết quả
Truy cập `http://localhost:5000` trên trình duyệt để xem ứng dụng hoạt động.