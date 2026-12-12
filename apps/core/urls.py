from django.urls import path
from django.views.generic import RedirectView

from apps.core import views

app_name = "core"

# Anciennes adresses du site statique : redirections permanentes pour garder
# les liens partagés et le référencement.
LEGACY_PAGES = {
    "index.html": "core:home",
    "mon_club.html": "club:index",
    "la_vie_du_club.html": "news:index",
    "enseignement.html": "teaching:index",
    "competition.html": "competition:index",
    "contact.html": "core:contact",
}

urlpatterns = [
    path("", views.home, name="home"),
    path("contact/", views.contact, name="contact"),
    path("mentions-legales/", views.legal, name="legal"),
    path("robots.txt", views.robots_txt, name="robots"),
] + [path(old, RedirectView.as_view(pattern_name=new, permanent=True)) for old, new in LEGACY_PAGES.items()]
