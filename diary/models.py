
from django.db import models


class Diary(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Mentor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Intern(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    university = models.CharField(max_length=150)
    mentor = models.ForeignKey(Mentor, on_delete=models.SET_NULL, null=True, related_name='interns')
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.name


class Task(models.Model):
    STATUS_CHOICES = [
        ('TODO', 'To Do'),
        ('IN_PROGRESS', 'In Progress'),
        ('DONE', 'Done'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    intern = models.ForeignKey(Intern, on_delete=models.CASCADE, related_name='tasks')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
    due_date = models.DateField()
    
    def __str__(self):
        return f"{self.title} - {self.intern.name}"