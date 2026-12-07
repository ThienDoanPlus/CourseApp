from typing import Self, Any, Collection, Iterable, Sequence

from ckeditor.fields import RichTextField
from django.contrib.auth.models import User
from django.db import models
from django.db.models import QuerySet, Field, Model


class BaseModel(models.Model):
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)
    class Meta:
        abstract = True
        ordering = ['-id'] #sắp xếp giảm theo id

class Category(models.Model):
    title = models.CharField(max_length=100)
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.title

class Tag(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name

class Course(BaseModel):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=255)
    subject = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to='courseApis/%Y/%m/%d', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.RESTRICT)
    # Một khóa học có nhiều khóa tiên quyết và một khóa học cóc thể là tiên quyết của nhiều khóa học khác
    pre_courses = models.ManyToManyField('self', symmetrical=False, null = True, blank=True)
    tags = models.ManyToManyField('Tag')
    
    class Meta:
        unique_together = (('subject', 'category'),) # nghĩa là không được trùng subject trong 1 category

    # def __str__ dùng để in ra tên của category
    def __str__(self):
        return self.subject

class Lesson(BaseModel):
    subject = models.CharField(max_length=255, null=False)
    content = RichTextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE,
                               related_name='lessons', related_query_name='my_lesson',)
    tags = models.ManyToManyField('Tag')
    orders = models.SmallIntegerField(default=0)
    viewers = models.ManyToManyField(User, through='LessonViewer', related_name='lessons')
    image = models.ImageField(upload_to='lessons/%Y/%m/%d', null=True, blank=True)
    def __str__(self):
        return self.subject
    class Meta:
        unique_together = (('course', 'subject'),)

class LessonViewer(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    counter = models.IntegerField(default=0)
    reading_date = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = (('user', 'lesson'),)  # 1 bài học chỉ có duy nhất 1 người quan tâm



# relationship one to one
class CVOnline(BaseModel):
    intro = models.TextField()
    from_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    to_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    # Mỗi user chỉ có một CVOnline
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    class Meta:
        ordering = ('-user',)

# kế thừa model
class BaseAction (models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = (('user', 'lesson'),)
        abstract = True
        ordering = ['-id'] #sắp xếp giảm theo id

class Like(BaseAction):
    active = models.BooleanField(default=False)
    class Meta:
        unique_together = (('user', 'lesson'),)

class Rating(BaseAction):
    active = models.DecimalField(max_digits=2, decimal_places=1, default=0)

# Multi-table Inheritance
class MyUser(User):
    avatar = models.ImageField(upload_to='courseApis/%Y/%m/%d', null=True, blank=True)
    # tự động tạo lk one to one lên model cha nếu muuốn thay đổi thì tạo 1 onetooneField
    rollback = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, parent_link=True)

# Proxy Model
class Guest(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

class MyGuest(Guest):
    class Meta:
        proxy = True

    def do_something(self):
        pass

class Comment(BaseAction):
    content = models.TextField()
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.content