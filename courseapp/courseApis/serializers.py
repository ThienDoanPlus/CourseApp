from rest_framework.serializers import ModelSerializer
from .models import Course, Category, Tag, Lesson

# /categories/
class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

# /courses/
class CourseSerializer(ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'subject', 'image','created_date', 'category_id']

# /tags/
class TagSerializer(ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

