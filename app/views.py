from django.http import HttpResponse
from django.shortcuts import render

from app.models import Details, History_operation, Stages, Work_pieces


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
    return render(request, 'index.html')