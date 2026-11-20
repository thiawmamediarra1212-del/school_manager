
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

from .models import Teacher
from .forms import TeacherForm


def teacher_list(request):
    context = {
        "teachers": Teacher.objects.all()
    }
    return render(request, "teachers/teacher_list.html", context)


def teacher_detail(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    context = {
        "teacher": teacher
    }
    return render(request, "teachers/teacher_detail.html", context)


def teacher_create(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)

        if form.is_valid():
            teacher = form.save()
            messages.success(request, f"{teacher} a été ajouté(e).")
            return redirect("teachers:list")

    else:
        form = TeacherForm()

    context = {
        "form": form,
        "title": "Ajouter un enseignant"
    }

    return render(request, "teachers/teacher_form.html", context)
