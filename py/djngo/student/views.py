from django.shortcuts import render, get_object_or_404

from .models import Student


def Nav(request):
    return render(request, 'student/navbar.html')


def home(request):
    students = Student.objects.all().order_by('name')
    return render(request, 'student/frontend.html', {'students': students})



def about(request):
    return render(request, 'student/about.html')


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')

        Student.objects.create(
            name=name,
            age=age,
            mail=email
        )

        return render(request, 'student/add_student.html', {'success': True})

    return render(request, 'student/add_student.html')



def std_list(request):
    students = Student.objects.all().order_by('name')
    return render(request, 'student/frontend.html', {'students': students})


def std_detail(request, std_id):
    student = Student.objects.all().order_by('id');
    for balak in student:
        if balak.id == std_id:
            student = balak
            break
        
    return render(request, 'student/student_detail.html', {'student': student})

