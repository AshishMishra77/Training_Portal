from django.contrib import admin
from .models import Course, Trainer, Student

# Register your models here.

class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_name', 'duration']
    search_fields = ['course_name']

class TrainerAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'expertise', 'email']
    search_fields = ['first_name', 'last_name', 'expertise']

class StudentAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'enrolled_course', 'trainer', 'is_active']
    list_filter = ['is_active', 'enrolled_course']
    list_editable = ['is_active']
    search_fields = ['first_name', 'last_name', 'email']
    list_display_links = ['first_name','email']



admin.site.register(Course, CourseAdmin)
admin.site.register(Trainer, TrainerAdmin)
admin.site.register(Student, StudentAdmin)
