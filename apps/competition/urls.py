from django.urls import path

from apps.competition import views

app_name = "competition"

urlpatterns = [
    path("", views.index, name="index"),
]
