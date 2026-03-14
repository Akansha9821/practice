from learn.views import Home, Add_Student, Delete_Student, Edit_Student
from django.urls import path


urlpatterns = [
    path('', Home.as_view(), name="home"),
    path('add/', Add_Student.as_view(), name='add_student'),
    path('delete_student/', Delete_Student.as_view(), name='delete_student'),
    path('edit_student/<int:id>/', Edit_Student.as_view(), name='edit_student')
]