from django import forms
from .models import Trainer, Student

class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = '__all__'
        widgets = {
            'joining_date': forms.DateInput(attrs={'type': 'date'})
        }

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        widgets = {
            'joining_date': forms.DateInput(attrs={'type': 'date'})
        }