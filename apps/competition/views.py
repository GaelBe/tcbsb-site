from django.shortcuts import render

from apps.competition.models import Team, Tournament
from apps.core.models import Document


def index(request):
    teams = Team.objects.filter(is_active=True).prefetch_related("results")
    groups = [(label, [t for t in teams if t.category == value]) for value, label in Team.Category.choices]
    context = {
        "team_groups": [(label, items) for label, items in groups if items],
        "tournaments": Tournament.objects.filter(is_visible=True).prefetch_related("results"),
        "documents": Document.objects.filter(is_visible=True, page=Document.Page.COMPETITION),
    }
    return render(request, "competition/index.html", context)
