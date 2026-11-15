from django.shortcuts import render, get_object_or_404
from .models import Teacher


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