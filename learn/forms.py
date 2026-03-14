from django import forms

from .models import Student

class AddStudentForm(forms.ModelForm):
    
    class Meta:
        model = Student
        fields = ("name","roll_number", "city")
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-cantrol'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-cantrol'}),
            'city': forms.TextInput(attrs={'class': 'form-cantrol'}),

        }
