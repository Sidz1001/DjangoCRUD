from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

# use relative import for models within app
from .models import Student
from .forms import StudentForm

# Create your views here.
def index(request):
    return render(request, 'users/index.html')

def create_student(request):
    # display form and handle submission
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()

            return redirect('admindashboard')  # redirect to students list after saving
    else:
        form = StudentForm()

    return render(request, 'users/addstudent.html', {'form': form})

def admin_dashboard(request):
    records = Student.objects.all()
    return render(request, 'admin/admindashboard.html', {'records': records})

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('admindashboard')
    else:
        form = StudentForm(instance=student)
    return render(request, 'users/addstudent.html', {'form': form})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('admindashboard')

def students(request):
    records = Student.objects.all()
    return render(request, 'admin/admindashboard.html', {'records': records})