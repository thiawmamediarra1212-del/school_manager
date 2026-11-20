
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages

from .forms import StudentForm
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


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            student = form.save()
            messages.success(request, f"{student} a été inscrit(e).")
            return redirect("students:detail", id=student.id)

    else:
        form = StudentForm()

    return render(request, "students/student_form.html", {
        "form": form,
        "title": "Inscrire un étudiant",
    })


def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                f"La fiche de {student} a été mise à jour."
            )
            return redirect("students:detail", id=student.id)

    else:
        form = StudentForm(instance=student)

    return render(request, "students/student_form.html", {
        "form": form,
        "title": f"Modifier {student}",
        "student": student,
    })


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        name = str(student)
        student.delete()
        messages.success(request, f"{name} a été supprimé(e).")
        return redirect("students:list")

    return render(request, "students/student_confirm_delete.html", {
        "student": student
    })
