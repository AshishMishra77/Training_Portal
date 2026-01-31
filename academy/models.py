from django.db import models

# Create your models here.

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    description = models.CharField(max_length=1000)
    duration = models.IntegerField(help_text="No. of Days in weeks")
    course_image = models.ImageField(upload_to='courses/', blank=True, null=True) #pillow needed 
    

    def __str__(self):
        return self.course_name


class Trainer(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    expertise = models.CharField(max_length=100)
    trainer_photo = models.ImageField(upload_to='trainers/', blank=True, null=True) #installed pillow for the image field
    is_active = models.BooleanField(default = True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    enrolled_course = models.ForeignKey(Course, on_delete=models.CASCADE)
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, null=True, blank = True)
    student_photo = models.ImageField(upload_to='students/', blank=True, null=True) #installed pillow for the image field


    def __str__(self):
        return f"{self.first_name} {self.last_name}"
