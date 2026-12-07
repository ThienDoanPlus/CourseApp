from . import paginators
from rest_framework import viewsets, permissions, pagination
from .models import Course, Category, Lesson, Tag
from .serializers import CourseSerializer, CategorySerializer

# GET /catagories/
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

# GET /courses/ và GET /courses/{course_id}/lessons/
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.filter(active=True)
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    pagination_class = paginators.CoursePaginator

    def get_queryset(self):
        queryset = self.queryset()
        q = self.request.query_params.get('q')
        if q:
            queryset = queryset.filter(subject__icontains=q)
        return queryset


    
