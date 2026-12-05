from django.urls import path

from app.views import (
    details,
    history_operation,
    index,
    stages,
    work_pieces,
    add_details,
)

urlpatterns = [
    path("", index),
    path("details/", details),
    path("history/", history_operation),
    path("stages/", stages),
    path("work_pieces/", work_pieces),
    path("add/details/", add_details),
]
