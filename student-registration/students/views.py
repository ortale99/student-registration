from django.shortcuts import render
from .forms import StudentForm


def registration(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            return render(request, "results.html", {
                "student": form.cleaned_data
            })

    else:
        form = StudentForm()

    return render(request, "registration.html", {
        "form": form
    })