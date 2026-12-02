from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from students.models import Student


@login_required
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