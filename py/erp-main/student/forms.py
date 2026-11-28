from django import forms
from .models import Department, Course, Student

class StudentSearchForm(forms.Form):
    SORT_CHOICES = [
        ("name", "Name (A-Z)"),
        ("-name", "Name (Z-A)"),
        ("age", "Age (Youngest first)"),
        ("-age", "Age (Oldest first)"),
    ]

    q = forms.CharField(required=False, label="Search by name")
    sort = forms.ChoiceField(choices=SORT_CHOICES, required=False, label="Sort by")


class AddStudentForm(forms.Form):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField()
    email = forms.EmailField()
    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        required=False,
        empty_label="-- Select Department --"
    )
    courses = forms.ModelMultipleChoiceField(
        queryset=Course.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )
    bio = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'rows': 4, 'cols': 50}),
        label="Bio (Profile)"
    )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and Student.objects.filter(email=email).exists():
            raise forms.ValidationError("A student with this email already exists.")
        return email

