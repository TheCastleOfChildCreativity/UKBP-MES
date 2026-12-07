from django.urls import path

from app.views import (
    details,
    history_operation,
    index,
    stages,
    work_pieces,
    add_details,
    add_work_pieces,
    add_history,
    add_stages,
)

urlpatterns = [
    path("", index),
    path("details/", details),
    path("history/", history_operation),
    path("stages/", stages),
    path("work_pieces/", work_pieces),
    path("add/details/", add_details),
    path("add/work_pieces/", add_work_pieces),
    path("add/history/", add_history),
    path("add/stages/", add_stages),
]
