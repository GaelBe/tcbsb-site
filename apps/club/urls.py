from django.urls import path

from apps.club import views

app_name = "club"

urlpatterns = [
    path("", views.index, name="index"),
]
