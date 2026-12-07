import os
from decimal import Decimal
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'courseapp.settings')
django.setup()

from courseApis.models import (
    Category,
    Course,
    Lesson,
    Tag,
    LessonViewer,
    CVOnline,
    Like,
    Rating,
    MyUser,
    Guest,
)


def seed():
    # 1. Category (10 dòng)
    categories_data = [
        ('Lập trình Web', 'lap-trinh-web'),
        ('Lập trình Di động', 'lap-trinh-di-dong'),
        ('Trí tuệ Nhân tạo', 'tri-tue-nhan-tao'),
        ('Khoa học Dữ liệu', 'khoa-hoc-du-lieu'),
        ('Cơ sở Dữ liệu', 'co-so-du-lieu'),
        ('DevOps & Cloud', 'devops-cloud'),
        ('An toàn Thông tin', 'an-toan-thong-tin'),
        ('Kiểm thử Phần mềm', 'kiem-thu-phan-mem'),
        ('Thiết kế UI/UX', 'thiet-ke-ui-ux'),
        ('Cấu trúc Dữ liệu & Giải thuật', 'cau-truc-du-lieu-giai-thuat'),
    ]
    categories = []
    for title, name in categories_data:
        obj, _ = Category.objects.get_or_create(name=name, defaults={'title': title})
        categories.append(obj)

    # 2. Tag (10 dòng)
    tag_names = [
        'Python',
        'Django',
        'JavaScript',
        'React',
        'MySQL',
        'Docker',
        'Machine Learning',
        'REST API',
        'Git',
        'HTML/CSS',
    ]
    tags = []
    for name in tag_names:
        obj, _ = Tag.objects.get_or_create(name=name)
        tags.append(obj)

    # 3. Course (10 dòng)
    courses_data = [
        ('Python Cơ Bản', 'Python Cơ Bản', 'Nền tảng lập trình Python từ số 0 cho người mới bắt đầu.', categories[0]),
        ('Django Web Backend', 'Django Web Backend', 'Xây dựng ứng dụng web và RESTful API với Django Framework.', categories[0]),
        ('ReactJS Hiện Đại', 'ReactJS Hiện Đại', 'Phát triển giao diện SPA chuyên nghiệp với React Hooks.', categories[0]),
        ('React Native Toàn Tập', 'React Native Toàn Tập', 'Lập trình ứng dụng iOS và Android đa nền tảng.', categories[1]),
        ('Nhập môn Machine Learning', 'Nhập môn Machine Learning', 'Các thuật toán học máy cơ bản với Scikit-Learn.', categories[2]),
        ('Phân tích Dữ liệu với Pandas', 'Phân tích Dữ liệu với Pandas', 'Xử lý, làm sạch và trực quan hóa dữ liệu thực tế.', categories[3]),
        ('Thiết kế & Tối ưu MySQL', 'Thiết kế & Tối ưu MySQL', 'Chuẩn hóa CSDL, đánh Index và tối ưu truy vấn SQL.', categories[4]),
        ('Docker & CI/CD Thực Chiến', 'Docker & CI/CD Thực Chiến', 'Đóng gói và triển khai ứng dụng tự động với Docker.', categories[5]),
        ('Bảo mật Ứng dụng Web', 'Bảo mật Ứng dụng Web', 'Phòng chống OWASP Top 10: SQLi, XSS, CSRF.', categories[6]),
        ('Thuật toán Thực chiến', 'Thuật toán Thực chiến', 'Cấu trúc dữ liệu và giải thuật phục vụ phỏng vấn kỹ thuật.', categories[9]),
    ]
    courses = []
    for title, subject, description, category in courses_data:
        obj, _ = Course.objects.get_or_create(
            subject=subject,
            defaults={
                'title': title,
                'description': description,
                'category': category,
                'active': True,
            },
        )
        courses.append(obj)

    # Quan hệ khóa học tiên quyết (Course.pre_courses - 10 liên kết)
    prereq_pairs = [
        (1, 0),  # Django cần Python
        (1, 6),  # Django cần MySQL
        (3, 2),  # React Native cần ReactJS
        (4, 0),  # Machine Learning cần Python
        (4, 5),  # Machine Learning cần Pandas
        (5, 0),  # Pandas cần Python
        (7, 1),  # Docker cần Django
        (8, 1),  # Bảo mật Web cần Django
        (8, 6),  # Bảo mật Web cần MySQL
        (9, 0),  # Thuật toán cần Python
    ]
    for course_idx, pre_idx in prereq_pairs:
        courses[course_idx].pre_courses.add(courses[pre_idx])

    # 4. Lesson (10 dòng - phân bổ khác nhau để biểu đồ Chart.js sinh động)
    lessons_data = [
        (courses[0], 'Bài 1: Cài đặt Python và môi trường ảo', '<p>Hướng dẫn cài đặt Python 3 và tạo <strong>venv</strong>.</p>', [0, 8]),
        (courses[0], 'Bài 2: Biến, kiểu dữ liệu và vòng lặp', '<p>Làm quen với list, dict, tuple và vòng lặp for/while.</p>', [0]),
        (courses[0], 'Bài 3: Hàm và Lập trình hướng đối tượng', '<p>Định nghĩa class, kế thừa và đóng gói trong Python.</p>', [0]),
        (courses[1], 'Bài 1: Khởi tạo dự án Django', '<p>Sử dụng <code>django-admin startproject</code> và <code>startapp</code>.</p>', [0, 1]),
        (courses[1], 'Bài 2: Thiết kế Models và Migrations', '<p>Tạo bảng MySQL bằng Django ORM và chạy migrate.</p>', [1, 4]),
        (courses[1], 'Bài 3: Tùy biến Django AdminSite', '<p>Tạo trang thống kê với Chart.js trong AdminSite.</p>', [1, 2]),
        (courses[2], 'Bài 1: JSX, Component và Props', '<p>Tư duy chia nhỏ giao diện bằng Functional Component.</p>', [2, 3, 9]),
        (courses[2], 'Bài 2: Quản lý State với useState & useEffect', '<p>Gọi REST API và cập nhật giao diện động.</p>', [2, 3, 7]),
        (courses[4], 'Bài 1: Hồi quy tuyến tính (Linear Regression)', '<p>Xây dựng mô hình dự đoán giá trị liên tục.</p>', [0, 6]),
        (courses[6], 'Bài 1: Composite Index và tối ưu JOIN', '<p>Hiểu quy tắc Leftmost Prefix khi đánh chỉ mục MySQL.</p>', [4]),
    ]
    lessons = []
    for course, subject, content, tag_indices in lessons_data:
        obj, _ = Lesson.objects.get_or_create(
            course=course,
            subject=subject,
            defaults={'content': content, 'active': True},
        )
        obj.tags.add(*[tags[i] for i in tag_indices])
        lessons.append(obj)

    # 5. MyUser (10 dòng - đồng thời tạo 10 User trong auth_user)
    users_data = [
        ('student01', 'An', 'Nguyễn Văn', 'student01@courseapp.vn'),
        ('student02', 'Bình', 'Trần Thị', 'student02@courseapp.vn'),
        ('student03', 'Cường', 'Lê Quốc', 'student03@courseapp.vn'),
        ('student04', 'Dung', 'Phạm Mỹ', 'student04@courseapp.vn'),
        ('student05', 'Hải', 'Hoàng Minh', 'student05@courseapp.vn'),
        ('student06', 'Hương', 'Vũ Thu', 'student06@courseapp.vn'),
        ('student07', 'Khoa', 'Đặng Anh', 'student07@courseapp.vn'),
        ('student08', 'Lan', 'Bùi Ngọc', 'student08@courseapp.vn'),
        ('student09', 'Minh', 'Đỗ Quang', 'student09@courseapp.vn'),
        ('student10', 'Trang', 'Ngô Thanh', 'student10@courseapp.vn'),
    ]
    users = []
    for username, first_name, last_name, email in users_data:
        user, created = MyUser.objects.get_or_create(
            username=username,
            defaults={
                'first_name': first_name,
                'last_name': last_name,
                'email': email,
            },
        )
        if created:
            user.set_password('123456')
            user.save()
        users.append(user)

    # 6. LessonViewer (10 dòng)
    for i in range(10):
        LessonViewer.objects.get_or_create(
            user=users[i],
            lesson=lessons[i],
            defaults={'counter': (i + 1) * 2, 'active': True},
        )

    # 7. CVOnline (10 dòng - OneToOne với User)
    cv_intros = [
        'Sinh viên năm 4 CNTT, đam mê Python và Django Backend.',
        'Lập trình viên Frontend ReactJS với 1 năm kinh nghiệm.',
        'Kỹ sư dữ liệu mới ra trường, thành thạo SQL và Pandas.',
        'Yêu thích phát triển ứng dụng di động bằng React Native.',
        'Định hướng AI/Machine Learning, có kinh nghiệm xử lý ảnh.',
        'Fullstack Developer sử dụng Django và React.',
        'Quan tâm đến DevOps, Docker và triển khai hệ thống Linux.',
        'Thực tập sinh QA/Tester, biết viết test tự động bằng Python.',
        'Thiết kế UI/UX kết hợp lập trình HTML/CSS/JS.',
        'Yêu thích thuật toán và tối ưu hiệu năng cơ sở dữ liệu.',
    ]
    for i in range(10):
        CVOnline.objects.get_or_create(
            user=users[i],
            defaults={
                'intro': cv_intros[i],
                'from_salary': Decimal(str(800 + i * 100)),
                'to_salary': Decimal(str(1200 + i * 150)),
                'active': True,
            },
        )

    # 8. Like (10 dòng)
    for i in range(10):
        Like.objects.get_or_create(
            user=users[i],
            lesson=lessons[i],
            defaults={'active': i % 3 != 0},
        )

    # 9. Rating (10 dòng)
    for i in range(10):
        Rating.objects.get_or_create(
            user=users[i],
            lesson=lessons[i],
            defaults={'active': i % 2 == 0},
        )

    # 10. Guest (10 dòng)
    guests_data = [
        ('Tuấn', 'Nguyễn'),
        ('Linh', 'Trần'),
        ('Đức', 'Lê'),
        ('Ngọc', 'Phạm'),
        ('Nam', 'Hoàng'),
        ('Thảo', 'Vũ'),
        ('Khánh', 'Đặng'),
        ('Yến', 'Bùi'),
        ('Long', 'Đỗ'),
        ('Vy', 'Ngô'),
    ]
    for first_name, last_name in guests_data:
        Guest.objects.get_or_create(first_name=first_name, last_name=last_name)

    print('=== KẾT QUẢ SEED DỮ LIỆU ===')
    for model in [Category, Tag, Course, Lesson, MyUser, LessonViewer, CVOnline, Like, Rating, Guest]:
        print(f'{model.__name__:15s}: {model.objects.count()} dòng')


if __name__ == '__main__':
    seed()
