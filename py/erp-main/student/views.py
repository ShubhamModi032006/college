from django.shortcuts import render, get_object_or_404, redirect
from .models import Student, Department, Course, StdProfile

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
        department_id = request.POST.get('department')
        course_ids = request.POST.getlist('courses')
        bio = request.POST.get('bio')

        department = Department.objects.filter(id=department_id).first() if department_id else None

        student = Student.objects.create(
            name=student_name,
            age=student_age,
            email=student_email,
            department=department
        )

        if course_ids:
            courses = Course.objects.filter(id__in=course_ids)
            student.course.set(courses)

        if bio:
            StdProfile.objects.create(student=student, bio=bio)

        return redirect('student_list')

    departments = Department.objects.all()
    courses = Course.objects.all()
    return render(request, 'student/add_student.html', {
        'departments': departments,
        'courses': courses
    })

def student_list(request):
    data = Student.objects.all()
    return render(request, 'student/student_list.html', {'data': data})

def student_detail(request, id):
    data = get_object_or_404(Student, pk=id)
    return render(request, 'student/student_detail.html', {'data': data})