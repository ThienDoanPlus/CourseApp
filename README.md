# CourseAppV2

Dự án web **E-Course App** sử dụng **Django 5.2.19** (Python 3.11) kết nối **MySQL** thông qua **PyMySQL**.

---

## 1. Các lệnh đã chạy để khởi tạo dự án

### 1.1. Clone repository & tạo môi trường ảo (`venv`)
```bash
git clone git@github.com:ThienDoanPlus/CourseApp.git
cd CourseApp

# Tạo môi trường ảo Python
python3 -m venv venv

# Kích hoạt môi trường ảo (macOS / Linux)
source venv/bin/activate

# Kích hoạt môi trường ảo (Windows)
# venv\Scripts\activate
```

### 1.2. Cài đặt thư viện
```bash
pip install django==5.2.19
pip install pymysql==1.2.4
```

### 1.3. Tạo Django project & app
```bash
# Tạo Django project
django-admin startproject courseapp

# Di chuyển vào thư mục project
cd courseapp

# Tạo Django app courseApis
python manage.py startapp courseApis

# Chạy thử server phát triển
python manage.py runserver
```

### 1.4. Xuất danh sách thư viện ra `requirements.txt`
```bash
# Chạy ở thư mục gốc CourseApp/
pip freeze > requirements.txt
```

---

## 2. Các lệnh cần dùng khi cài đặt & chạy dự án

### 2.1. Cài đặt môi trường từ đầu (khi clone về máy mới)
```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2.2. Tạo cơ sở dữ liệu MySQL
Kết nối MySQL và tạo database `coursedb` (theo cấu hình trong `courseapp/courseapp/settings.py`):
```bash
mysql -u root -p
```
```sql
CREATE DATABASE coursedb CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2.3. Quản lý Migration & Database
*(Chạy trong thư mục `courseapp/`, khi đã kích hoạt `venv`)*
```bash
cd courseapp

# Tạo file migration từ các model trong models.py
python manage.py makemigrations

# Hoặc chỉ tạo migration cho app courseApis
python manage.py makemigrations courseApis

# Áp dụng migration vào cơ sở dữ liệu
python manage.py migrate

# Kiểm tra trạng thái các migration
python manage.py showmigrations
```

### 2.4. Tạo tài khoản Admin & chạy server
```bash
# Tạo tài khoản quản trị (superuser)
python manage.py createsuperuser

# Chạy server phát triển (mặc định http://127.0.0.1:8000/)
python manage.py runserver

# Chạy trên cổng khác (ví dụ 8080)
python manage.py runserver 8080
```
- Trang chủ: `http://127.0.0.1:8000/`
- Trang quản trị: `http://127.0.0.1:8000/admin/`

### 2.5. Các lệnh Django & Python hữu ích khác
```bash
# Kiểm tra lỗi cấu hình dự án
python manage.py check

# Mở Django interactive shell để thử nghiệm truy vấn ORM
python manage.py shell

# Chạy unit test
python manage.py test

# Cập nhật requirements.txt sau khi cài thêm thư viện mới
pip freeze > ../requirements.txt

# Thoát môi trường ảo
deactivate
```

---

## 3. Các lệnh Git thường dùng

```bash
# Kiểm tra trạng thái thay đổi
git status

# Đưa các file thay đổi vào staging
git add .

# Tạo commit
git commit -m "Mô tả thay đổi"

# Đẩy code lên nhánh main
git push origin main

# Kéo code mới nhất từ remote về
git pull origin main
```

---

## 4. Lưu ý cấu hình trước khi chạy `makemigrations` / `migrate`

1. **Đăng ký app `courseApis`**: Thêm `'courseApis.apps.CourseapisConfig'` (hoặc `'courseApis'`) vào `INSTALLED_APPS` trong `courseapp/courseapp/settings.py` để Django nhận diện model `Category` và `Course`.
2. **Kích hoạt driver PyMySQL**: Gọi `pymysql.install_as_MySQLdb()` trong `courseapp/courseapp/__init__.py` (hoặc ngay sau `import pymysql` trong `settings.py`) khi dùng `django.db.backends.mysql` với PyMySQL.
3. **File cần loại trừ khỏi Git**: Không nên commit `.DS_Store` và thư mục `.idea/` lên repository (có thể thêm vào `.gitignore`).
