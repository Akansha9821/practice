from django.contrib import admin
from learn.models import Post, Student
# Register your models here.

admin.site.register(Post)
admin.site.register(Student)


class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'roll', 'city']