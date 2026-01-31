from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import permission_required

from .models import Trainer, Student, Course
from .forms import TrainerForm, StudentForm


# ===================== HOME / DASHBOARD =====================

# @login_required
# @permission_required('academy.view_course', raise_exception=True)
def home(request):
    """
    Dashboard page
    Admin + Student (via course permission)
    """
    context = {
        'total_courses': Course.objects.count(),
        'total_trainers': Trainer.objects.count(),
        'total_students': Student.objects.count(),
    }
    return render(request, 'home.html', context)


# ===================== COURSES =====================

# @login_required
# @permission_required('academy.view_course', raise_exception=True)
def course_list(request):
    """
    Admin + Student
    """
    courses = Course.objects.all()
    return render(request, 'courses.html', {'courses': courses})


# ===================== TRAINERS =====================

# @login_required
# @permission_required('academy.view_trainer', raise_exception=True)
def trainer_list(request):
    """
    Admin + Student
    """
    trainers = Trainer.objects.all()
    return render(request, 'trainers.html', {'trainers': trainers})


# @login_required
# @permission_required('academy.view_trainer', raise_exception=True)
def trainer_detail(request, id):
    """
    Admin only (students/trainers cannot modify)
    """
    trainer = get_object_or_404(Trainer, id=id)
    return render(request, "trainer_detail.html", {"trainer": trainer})


# @login_required
@permission_required('academy.change_trainer', raise_exception=True)
def edit_trainer(request, id):
    """
    Admin only
    """
    trainer = get_object_or_404(Trainer, id=id)

    if not trainer.is_active:
        messages.error(request, "Inactive trainer cannot be edited ❌", extra_tags="trainer")
        return redirect("trainer_list")

    if request.method == "POST":
        form = TrainerForm(request.POST, request.FILES, instance=trainer)
        if form.is_valid():
            form.save()
            messages.success(request, "Trainer updated successfully ✏️", extra_tags="trainer")
            return redirect("trainer_list")
    else:
        form = TrainerForm(instance=trainer)

    return render(request, "edit_trainer.html", {"form": form, "trainer": trainer})


# @login_required
@permission_required('academy.delete_trainer', raise_exception=True)
def delete_trainer(request, id):
    """
    Admin only
    """
    trainer = get_object_or_404(Trainer, id=id)

    if request.method == "POST":
        trainer.is_active = False
        trainer.save()
        messages.error(request, "Trainer deleted successfully 🗑️", extra_tags="trainer")
        return redirect("trainer_list")

    return render(request, "trainer_confirm_delete.html", {"trainer": trainer})


# @login_required
@permission_required('academy.change_trainer', raise_exception=True)
def trainer_restore(request, id):
    """
    Admin only
    """
    trainer = get_object_or_404(Trainer, id=id)
    trainer.is_active = True
    trainer.save()
    messages.success(request, "Trainer restored successfully ♻️", extra_tags="trainer")
    return redirect("trainer_list")


# ===================== STUDENTS =====================

# @login_required
def student_list(request):
    """
    Admin + Trainer + Student
    (student detail NOT allowed for student users)
    """
    students = Student.objects.all()
    return render(request, 'students.html', {'students': students})


# @login_required
# @permission_required('academy.view_student', raise_exception=True)
def student_detail(request, id):
    """
    Admin + Trainer ONLY
    Students cannot view other students' details
    """
    student = get_object_or_404(Student, id=id)
    return render(request, "student_detail.html", {"student": student})


# @login_required
@permission_required('academy.change_student', raise_exception=True)
def edit_student(request, id):
    """
    Admin only
    """
    student = get_object_or_404(Student, id=id)

    if not student.is_active:
        messages.error(request, "Inactive student cannot be edited ❌", extra_tags="student")
        return redirect("student_list")

    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully ✏️", extra_tags="student")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)

    return render(request, "edit_student.html", {"form": form, "student": student})


# @login_required
@permission_required('academy.delete_student', raise_exception=True)
def delete_student(request, id):
    """
    Admin only
    """
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.is_active = False
        student.save()
        messages.error(request, "Student deleted successfully 🗑️", extra_tags="student")
        return redirect("student_list")

    return render(request, "student_confirm_delete.html", {"student": student})


# @login_required
@permission_required('academy.change_student', raise_exception=True)
def student_restore(request, id):
    """
    Admin only
    """
    student = get_object_or_404(Student, id=id)
    student.is_active = True
    student.save()
    messages.success(request, "Student restored successfully ♻️", extra_tags="student")
    return redirect("student_list")
