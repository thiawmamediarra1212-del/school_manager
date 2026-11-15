from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Student


def home(request):
    return HttpResponse(
        "<h1>Bienvenue dans School Manager</h1>"
    )


def student_list(request):
    query = request.GET.get("q", "")
    classe = request.GET.get("classe", "")

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    if classe:
        students = students.filter(classe=classe)

    context = {
        "students": students,
        "query": query,
        "classe": classe,
    }

    return render(request, "students/student_list.html", context)


def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    context = {"student": student}
    return render(request, "students/student_detail.html", context)


def students_by_class(request, classe):
    students = Student.objects.filter(classe=classe)
    context = {"students": students}
    return render(request, "students/student_list.html", context)


def about(request):
    return HttpResponse(
        "School Manager est une application de gestion d'école."
    )