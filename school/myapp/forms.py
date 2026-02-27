from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['firstname', 'lastname', 'age', 'course']
        widgets = {
            'firstname': forms.TextInput(attrs={'class': 'form-control'}),
            'lastname': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'course': forms.Select(choices=[
                ('MIT', 'MIT'),
                ('CS', 'Computer Science'),
                ('IT', 'Information Technology'),
        ],attrs={'class': 'form-control'}
        )
        }