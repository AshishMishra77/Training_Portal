from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                          # Home / Dashboard

    path('courses/', views.course_list, name='course_list'),    # Courses list

    path('trainers/', views.trainer_list, name='trainer_list'), # Trainers list
    path('trainer/<int:id>/', views.trainer_detail, name='trainer_detail'),      # Trainer detail
    path('trainer/<int:id>/edit/', views.edit_trainer, name='edit_trainer'),      # Edit trainer
    path('trainer/<int:id>/delete/', views.delete_trainer, name='delete_trainer'),# Delete trainer
    path('trainer/<int:id>/restore/', views.trainer_restore, name='trainer_restore'), # Restore trainer

    path('students/', views.student_list, name='student_list'), # Students list
    path('student/<int:id>/', views.student_detail, name='student_detail'),       # Student detail
    path('student/<int:id>/edit/', views.edit_student, name='edit_student'),       # Edit student
    path('student/<int:id>/delete/', views.delete_student, name='delete_student'), # Delete student
    path('student/<int:id>/restore/', views.student_restore, name='student_restore'), # Restore student
]
