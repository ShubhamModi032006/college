from django.db import models

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, null=True, blank=True, related_name="students"
    )
    course = models.ManyToManyField(
        Course, related_name="students", blank=True
    )

    def __str__(self):
        return f"{self.name}, {self.age}, {self.email}"


class StdProfile(models.Model):
    student = models.OneToOneField(
        Student, on_delete=models.CASCADE
    )
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Profile of {self.student.name}"
