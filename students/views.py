from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LoginForm, RegisterForm, StudentForm, TeacherForm
from .models import Student, Teacher


# ==================== AUTHENTICATION ====================

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                f'Account "{user.username}" created successfully! You can now log in.',
            )
            return redirect('login')
    else:
        form = RegisterForm()

    return render(
        request,
        'students/register.html',
        {'active_page': 'register', 'form': form},
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.POST.get('next') or request.GET.get('next')
            return redirect(next_url or 'home')
    else:
        form = LoginForm(request)

    return render(
        request,
        'students/login.html',
        {
            'active_page': 'login',
            'form': form,
            'next': request.GET.get('next', ''),
        },
    )


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'You have been logged out.')
        return redirect('login')
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


# ==================== CORE PAGES ====================

@login_required
def home(request):
    return render(
        request,
        'students/home.html',
        {
            'active_page': 'home',
            'student_count': Student.objects.count(),
            'teacher_count': Teacher.objects.count(),
            'course_count': Student.objects.values('course').distinct().count(),
            'department_count': Teacher.objects.values('department').distinct().count(),
        },
    )


@login_required
def about(request):
    return render(
        request,
        'students/about.html',
        {
            'active_page': 'about',
            'student_count': Student.objects.count(),
            'teacher_count': Teacher.objects.count(),
        },
    )


# ==================== STUDENT CRUD ====================

@login_required
def student_list(request):
    query = request.GET.get('q', '').strip()
    selected_course = request.GET.get('course', '').strip()
    selected_year = request.GET.get('year_level', '').strip()

    students_qs = Student.objects.all().order_by('id')

    if query:
        students_qs = students_qs.filter(
            Q(student_id__icontains=query)
            | Q(name__icontains=query)
            | Q(email__icontains=query)
            | Q(course__icontains=query)
        )

    if selected_course:
        students_qs = students_qs.filter(course__iexact=selected_course)

    if selected_year.isdigit():
        students_qs = students_qs.filter(year_level=int(selected_year))

    paginator = Paginator(students_qs, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    courses = (
        Student.objects.values_list('course', flat=True)
        .distinct()
        .order_by('course')
    )

    return render(
        request,
        'students/student_list.html',
        {
            'active_page': 'list',
            'page_obj': page_obj,
            'students': page_obj,
            'courses': courses,
            'year_levels': [1, 2, 3, 4],
            'selected_course': selected_course,
            'selected_year': selected_year,
            'query': query,
            'total_count': students_qs.count(),
        },
    )


@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Student "{student.name}" was added successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(
        request,
        'students/student_form.html',
        {
            'active_page': 'list',
            'form': form,
            'form_title': 'Add New Student',
            'submit_label': 'Save Student',
        },
    )


@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Student "{student.name}" was updated successfully.')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {
            'active_page': 'list',
            'form': form,
            'student': student,
            'form_title': 'Update Student',
            'submit_label': 'Update Student',
        },
    )


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        name = student.name
        student.delete()
        messages.success(request, f'Student "{name}" was deleted successfully.')
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {
            'active_page': 'list',
            'student': student,
        },
    )


# ==================== TEACHER CRUD ====================

@login_required
def teacher_list(request):
    query = request.GET.get('q', '').strip()
    selected_department = request.GET.get('department', '').strip()

    teachers_qs = Teacher.objects.all().order_by('id')

    if query:
        teachers_qs = teachers_qs.filter(
            Q(teacher_id__icontains=query)
            | Q(name__icontains=query)
            | Q(email__icontains=query)
            | Q(subject__icontains=query)
            | Q(department__icontains=query)
        )

    if selected_department:
        teachers_qs = teachers_qs.filter(department__iexact=selected_department)

    paginator = Paginator(teachers_qs, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    departments = (
        Teacher.objects.values_list('department', flat=True)
        .distinct()
        .order_by('department')
    )

    return render(
        request,
        'students/teacher_list.html',
        {
            'active_page': 'teachers',
            'page_obj': page_obj,
            'teachers': page_obj,
            'departments': departments,
            'selected_department': selected_department,
            'query': query,
            'total_count': teachers_qs.count(),
        },
    )


@login_required
def teacher_create(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f'Teacher "{teacher.name}" was added successfully.')
            return redirect('teacher_list')
    else:
        form = TeacherForm()

    return render(
        request,
        'students/teacher_form.html',
        {
            'active_page': 'teachers',
            'form': form,
            'form_title': 'Add New Teacher',
            'submit_label': 'Save Teacher',
        },
    )


@login_required
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f'Teacher "{teacher.name}" was updated successfully.')
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)

    return render(
        request,
        'students/teacher_form.html',
        {
            'active_page': 'teachers',
            'form': form,
            'teacher': teacher,
            'form_title': 'Update Teacher',
            'submit_label': 'Update Teacher',
        },
    )


@login_required
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        name = teacher.name
        teacher.delete()
        messages.success(request, f'Teacher "{name}" was deleted successfully.')
        return redirect('teacher_list')

    return render(
        request,
        'students/teacher_confirm_delete.html',
        {
            'active_page': 'teachers',
            'teacher': teacher,
        },
    )
