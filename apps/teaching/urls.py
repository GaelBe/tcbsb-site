from django.urls import path

from apps.teaching import views

app_name = "teaching"

urlpatterns = [
    path("", views.index, name="index"),
]
