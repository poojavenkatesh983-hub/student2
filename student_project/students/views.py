from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm   # 👈 PLACE IT HERE


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/list.html', {'students': students})


def register_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = StudentForm()

    return render(request, 'students/register.html', {'form': form})