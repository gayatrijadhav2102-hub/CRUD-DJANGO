from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Student
from .forms import StudentForm


# Create your views here.
# def index(request):
#     form = StudentForm()
#     return render(request, "index.html", {"form": form})


def student_create(request):
    form = StudentForm(request.POST, instance=None)
    if form.is_valid():
        form.save()
        return redirect(student_view)
    return render(request, "index.html", {"form": form})


def student_view(request):
    data = Student.objects.all()
    return render(request, "allstudent.html", {"data": data})


def student_update(request, id):
    task = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=task)  # Existing task passed!
    if form.is_valid():
        form.save()
        return redirect(student_view)
    return render(request, "index.html", {"form": form})


def student_delete(request, id):
    data = get_object_or_404(Student, id=id)
    if request.method == "POST":
        data.delete()
        return redirect("student_view")
    return render(request, "studentdelete.html", {"data": data})
