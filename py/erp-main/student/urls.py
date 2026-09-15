from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('add_student/', views.add_student, name='add_student'),
    path('student_list/', views.student_list, name='student_list'),
    path('student_detail/<int:id>/', views.student_detail, name='student_detail'),
    path('department_list/', views.department_list, name='department_list'),
    path('department_detail/<int:id>/', views.department_detail, name='department_detail')
]
