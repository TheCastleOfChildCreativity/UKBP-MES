from django.http import HttpResponse
from django.shortcuts import render, redirect

from app.models import Details, History_operation, Stages, Work_pieces

from .forms import DetailsForm, WorkPiecesForm, HistoryForm, StagesForm


def details(request):
    details = Details.objects.all()
    context = {"details": details}
    return render(request, "details.html", context=context)


def history_operation(request):
    history_operation = History_operation.objects.all()
    context = {"history_operation": history_operation}
    return render(request, "history.html", context=context)


def stages(request):
    stages = Stages.objects.all()
    context = {"stages": stages}
    return render(request, "stages.html", context=context)


def work_pieces(request):
    work_pieces = Work_pieces.objects.all()
    context = {"work_pieces": work_pieces}
    return render(request, "work_pieces.html", context=context)


def index(request):
    return HttpResponse("index")


def add_details(request):
    error = ""
    if request.method == "POST":
        form = DetailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/details/")
        else:
            error = "Форма некорректна"
    stages = Stages.objects.all()
    form = DetailsForm()
    context = {"stages": stages, "form": form, "error": error}

    return render(request, "add_details.html", context=context)


def add_work_pieces(request):
    error = ""
    if request.method == "POST":
        form = WorkPiecesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/work_pieces/")
        else:
            error = "Форма некорректна"
    details = Details.objects.all()
    stages = Stages.objects.all()

    form = WorkPiecesForm()
    context = {"stages": stages, "details": details, "form": form, "error": error}

    return render(request, "add_work_pieces.html", context=context)


def add_history(request):
    error = ""
    if request.method == "POST":
        form = HistoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/history/")
        else:
            error = "Форма некорректна"
    work_pieces = Work_pieces.objects.all()
    stages = Stages.objects.all()

    form = HistoryForm()
    context = {
        "stages": stages,
        "work_pieces": work_pieces,
        "form": form,
        "error": error,
    }

    return render(request, "add_history.html", context=context)


def add_stages(request):
    error = ""
    if request.method == "POST":
        form = StagesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/stages/")
        else:
            error = "Форма некорректна"
    form = StagesForm()
    context = {
        "form": form,
        "error": error,
    }

    return render(request, "add_stages.html", context=context)
