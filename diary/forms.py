from django import forms
from .models import Diary, Mentor, Intern, Task


class DiaryForm(forms.ModelForm):

    class Meta:
        model = Diary
        fields = ['title', 'content']


class MentorForm(forms.ModelForm):
    class Meta:
        model = Mentor
        fields = '__all__'


class InternForm(forms.ModelForm):
    class Meta:
        model = Intern
        fields = '__all__'
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = '__all__'
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }