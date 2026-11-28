from django.shortcuts import render, get_object_or_404, redirect
from .models import Student, Department, Course, StdProfile
from .forms import StudentSearchForm, AddStudentForm

# Create your views here.

def home(request):
    return render(request, 'student/home.html')

def about(request):
    return render(request, 'student/about.html')

def add_student(request):
    if request.method == 'POST':
        form = AddStudentForm(request.POST)
        if form.is_valid():
            student = Student.objects.create(
                name=form.cleaned_data['name'],
                age=form.cleaned_data['age'],
                email=form.cleaned_data['email'],
                department=form.cleaned_data['department']
            )

            courses = form.cleaned_data.get('courses')
            if courses:
                student.course.set(courses)

            bio = form.cleaned_data.get('bio')
            if bio:
                StdProfile.objects.create(student=student, bio=bio)

            return redirect('student_list')
    else:
        form = AddStudentForm()

    # Old code without Django Form:
    # if request.method == 'POST':
    #     student_name = request.POST.get('name')
    #     student_age = request.POST.get('age')
    #     student_email = request.POST.get('email')
    #     department_id = request.POST.get('department')
    #     course_ids = request.POST.getlist('courses')
    #     bio = request.POST.get('bio')
    #
    #     department = Department.objects.filter(id=department_id).first() if department_id else None
    #
    #     student = Student.objects.create(
    #         name=student_name,
    #         age=student_age,
    #         email=student_email,
    #         department=department
    #     )
    #
    #     if course_ids:
    #         courses = Course.objects.filter(id__in=course_ids)
    #         student.course.set(courses)
    #
    #     if bio:
    #         StdProfile.objects.create(student=student, bio=bio)
    #
    #     return redirect('student_list')
    #
    # departments = Department.objects.all()
    # courses = Course.objects.all()
    # return render(request, 'student/add_student.html', {
    #     'departments': departments,
    #     'courses': courses
    # })

    return render(request, 'student/add_student.html', {'form': form})

def student_list(request):
    form = StudentSearchForm(request.GET)
    data = Student.objects.all()

    if form.is_valid():
        query = form.cleaned_data.get('q')
        sort = form.cleaned_data.get('sort')

        if query:
            data = data.filter(name__icontains=query)

        if sort:
            data = data.order_by(sort)

    return render(request, 'student/student_list.html', {
        'form': form,
        'data': data
    })

def student_detail(request, id):
    data = get_object_or_404(Student, pk=id)
    return render(request, 'student/student_detail.html', {'data': data})

def department_list(request):
    data = Department.objects.all()
    return render(request, 'student/department_list.html', {'data': data})

def department_detail(request, id):
    data = get_object_or_404(Department, pk=id)
    return render(request, 'student/department_detail.html', {'data': data})