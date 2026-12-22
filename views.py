

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from .models import Student


@login_required
def home(request):
    return render(request, 'home.html')


@login_required
def add_student(request):

    if request.method == 'POST':

        student_name = request.POST.get('student_name')
        register_number = request.POST.get('register_number')
        email = request.POST.get('email')
        programme = request.POST.get('programme')

        try:
            Student.objects.create(
                student_name=student_name,
                register_number=register_number,
                email=email,
                programme=programme
            )

            messages.success(request, 'Student added successfully!')
            return redirect('add_student')

        except IntegrityError:
            messages.error(request, 'Register number or email already exists!')

    return render(request, 'add_student.html')
