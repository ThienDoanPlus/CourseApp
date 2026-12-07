from ckeditor_uploader.widgets import CKEditorUploadingWidget
from django import forms
from django.contrib import admin
from django.contrib.auth.models import User
from django.db.models import Count
from django.template.response import TemplateResponse
from django.urls import path
from django.utils.safestring import mark_safe

from .models import Category, Course, Lesson, Comment, Tag

class LessonForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget())
    class Meta:
        model = Lesson
        fields = '__all__'

class LessonTagInlineAdmin(admin.TabularInline):
    model = Lesson.tags.through

class LessonAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'created_date', 'course']
    list_filter = ['subject', 'created_date']
    search_fields = ['subject', 'course__subject']
    inlines = [LessonTagInlineAdmin,]
    form = LessonForm

class LessonInlineAdmin(admin.StackedInline):
    model = Lesson
    fk_name = 'course'



class TagAdmin(admin.ModelAdmin):
    inlines = [LessonTagInlineAdmin,]

class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'description']
    search_fields = ['subject', 'category__name', 'title']
    readonly_fields = ['image_view']
    inlines = [LessonInlineAdmin]
    class Media:
        css = {
            'all': ('/static/css/style.css',)
        }
        js = ('/static/js/script.js',)


    def image_view(self, course):
        if course:
            return mark_safe(f'<img src="/static/{course.image.name}" width="100" height="100" />"')

class CourseAppAdminSite(admin.AdminSite):
    site_header = 'Hệ thống khóa học trực tuyến'

    def get_urls(self):
        return [
            path('courseApis-stats/', self.admin_view(self.stats_view), name='course-stats')
        ] + super().get_urls()

    def stats_view(self, request):
        count = Course.objects.filter(active=True).count()
        stats = list(
            Course.objects.annotate(lesson_count=Count('my_lesson'))
            .values('id', 'subject', 'lesson_count')
        )
        context = {
            **self.each_context(request),
            'title': 'Thống kê khóa học',
            'course_count': count,
            'course_stats': stats,
        }
        return TemplateResponse(request, 'admin/course-stats.html', context)





admin.site = CourseAppAdminSite(name='myadmin')
admin.site.register(Course, CourseAdmin)
admin.site.register(Category)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Comment)
admin.site.register(Tag, TagAdmin)