from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Student, Teacher


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'First name'}),
    )
    last_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Last name'}),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'you@example.com'}),
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Enter your username', 'autofocus': True})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter your password'})
    )


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_id', 'name', 'age', 'course', 'email', 'year_level']
        widgets = {
            'student_id': forms.TextInput(attrs={'placeholder': 'e.g. 22-SN-0011'}),
            'name': forms.TextInput(attrs={'placeholder': 'Enter full name'}),
            'age': forms.NumberInput(attrs={'placeholder': 'e.g. 21', 'min': 15, 'max': 100}),
            'course': forms.TextInput(attrs={'placeholder': 'e.g. BSIT, BSCS, BSIS'}),
            'email': forms.EmailInput(attrs={'placeholder': 'student@example.com'}),
            'year_level': forms.NumberInput(attrs={'placeholder': '1 to 4', 'min': 1, 'max': 4}),
        }

    def clean_student_id(self):
        student_id = self.cleaned_data.get('student_id', '').strip()
        existing_student = Student.objects.filter(student_id__iexact=student_id)
        if self.instance.pk:
            existing_student = existing_student.exclude(pk=self.instance.pk)
        if existing_student.exists():
            raise forms.ValidationError('This student ID is already registered.')
        return student_id

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        existing_student = Student.objects.filter(email__iexact=email)
        if self.instance.pk:
            existing_student = existing_student.exclude(pk=self.instance.pk)
        if existing_student.exists():
            raise forms.ValidationError('This email address is already registered.')
        return email

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 2:
            raise forms.ValidationError('Name must be at least 2 characters long.')
        return name

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 15 or age > 100):
            raise forms.ValidationError('Age must be between 15 and 100.')
        return age

    def clean_year_level(self):
        year_level = self.cleaned_data.get('year_level')
        if year_level is not None and (year_level < 1 or year_level > 4):
            raise forms.ValidationError('Year level must be between 1 and 4.')
        return year_level


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['teacher_id', 'name', 'age', 'department', 'subject', 'email']
        widgets = {
            'teacher_id': forms.TextInput(attrs={'placeholder': 'e.g. 22-TC-0001'}),
            'name': forms.TextInput(attrs={'placeholder': 'Enter full name'}),
            'age': forms.NumberInput(attrs={'placeholder': 'e.g. 32', 'min': 21, 'max': 100}),
            'department': forms.TextInput(attrs={'placeholder': 'e.g. BSIT, BSCS, BSIS'}),
            'subject': forms.TextInput(attrs={'placeholder': 'e.g. Elective 4'}),
            'email': forms.EmailInput(attrs={'placeholder': 'teacher@example.com'}),
        }

    def clean_teacher_id(self):
        teacher_id = self.cleaned_data.get('teacher_id', '').strip()
        existing_teacher = Teacher.objects.filter(teacher_id__iexact=teacher_id)
        if self.instance.pk:
            existing_teacher = existing_teacher.exclude(pk=self.instance.pk)
        if existing_teacher.exists():
            raise forms.ValidationError('This teacher ID is already registered.')
        return teacher_id

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        existing_teacher = Teacher.objects.filter(email__iexact=email)
        if self.instance.pk:
            existing_teacher = existing_teacher.exclude(pk=self.instance.pk)
        if existing_teacher.exists():
            raise forms.ValidationError('This email address is already registered.')
        return email

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 2:
            raise forms.ValidationError('Name must be at least 2 characters long.')
        return name

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 21 or age > 100):
            raise forms.ValidationError('Age must be between 21 and 100.')
        return age
