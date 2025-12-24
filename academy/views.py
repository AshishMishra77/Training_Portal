from django.shortcuts import render
from .models import Course, Trainer, Student

def dashboard(request):
    total_courses = Course.objects.count()
    total_trainers = Trainer.objects.count()
    total_students = Student.objects.count()

    context = {
        'total_courses': total_courses,
        'total_trainers': total_trainers,
        'total_students': total_students,
    }

    return render(request, 'dashboard.html', context)

def home(request):
    context = {
        'total_courses': Course.objects.count(),
        'total_trainers': Trainer.objects.count(),
        'total_students': Student.objects.count(),
    }
    return render(request, 'home.html', context)



def course_list(request):
    courses = Course.objects.all()
    context = {
    'courses': courses
    }
    return render(request, 'courses.html', context)


def trainer_list(request):
    trainers = Trainer.objects.all()
    context = {
    'trainers': trainers
    }
    return render(request, 'trainers.html', context)



def student_list(request):
    students = Student.objects.all()
    context = {
    'students': students
    }
    return render(request, 'students.html', context)

