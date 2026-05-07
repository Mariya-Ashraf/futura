from django import forms

from cricketapp.models import Student, College


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields ="__all__"

from django import forms
from . models import College

class CollegeForm(forms.ModelForm):
    class Meta:
        model = College
        fields ="__all__"

