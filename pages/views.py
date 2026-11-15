from django.shortcuts import render
from students.models import Student


def home(request):
    nb_students = Student.objects.count()
    nb_active = Student.objects.filter(active=True).count()

    context = {
        "nb_students": nb_students,
        "nb_active": nb_active,
    }

    return render(request, "pages/home.html", context)


def about(request):
    return render(request, "pages/about.html")