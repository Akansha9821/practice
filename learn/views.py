from django.shortcuts import render, redirect
from django.http import request, HttpResponse
from django.views import View
from learn.models import Student
from learn.forms import AddStudentForm
from django.shortcuts import get_object_or_404


class Home(View):
     
     def get(self, request):
         qs = Student.objects.all()
         return render(request, 'core/home.html', {'data': qs})
     

class Add_Student(View):
     
     form_qs = AddStudentForm()
     
     def get(self, request):
          return render(request, 'core/add-student.html', {'form': self.form_qs})
     
     def post(self, request):
          
          fs = AddStudentForm(request.POST)
          if fs.is_valid():
              fs.save()
              return redirect('/')
          else:
              return render(request, 'core/add-student.html', {'form': self.form_qs})
          

class Delete_Student(View):
     
     def post(self, request):
          data = request.POST
          ide = data.get('id')
          studata = get_object_or_404(Student, id=ide)
          studata.delete()
          return redirect('/')
     

class Edit_Student(View):
     
     def get(self, request, id):
          print(id)
          stu = Student.objects.get(id=id)
          fm = AddStudentForm(instance=stu)
          return render(request, 'core/edit-student.html', {'form': fm})
     
     def post(self, request, id):
          print(id)
          stu = Student.objects.get(id=id)
          fm = AddStudentForm(request.POST, instance=stu)
          if fm.is_valid():
               fm.save()
               return redirect ('/') 

          return render(request, 'core/edit-student.html', {'form': fm})