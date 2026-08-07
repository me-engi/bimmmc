
# Register your models here.
from django.contrib import admin
from .models import Diary, Mentor, Intern, Task

admin.site.register(Diary)

@admin.register(Mentor)
class MentorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department')
    search_fields = ('name', 'email', 'department')

@admin.register(Intern)
class InternAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'university', 'mentor', 'start_date', 'end_date')
    list_filter = ('university', 'mentor')
    search_fields = ('name', 'email')

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'intern', 'status', 'due_date')
    list_filter = ('status', 'intern')
    search_fields = ('title', 'description')