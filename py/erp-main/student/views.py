from django.shortcuts import render, get_object_or_404
from .models import Student

# Create your views here.

def home(request):
    return render(request, 'student/home.html')

def about(request):
    return render(request, 'student/about.html')

def add_student(request):
    if request.method == 'POST':
        student_name = request.POST.get('name')
        student_age = request.POST.get('age')
        student_email = request.POST.get('email')
        Student.objects.create(name=student_name, age=student_age, email=student_email)

    return render(request, 'student/add_student.html')

def student_list(request):
    data = Student.objects.all()
    return render(request, 'student/student_list.html', {'data':data})

def student_detail(request, id):
    data = get_object_or_404(Student, pk=id)
    return render(request, 'student/student_detail.html', {'data':data})