from django.shortcuts import render

from apps.core.models import Document
from apps.teaching.models import Coach, ScheduleItem


def index(request):
    context = {
        "coaches": Coach.objects.all(),
        "schedule": ScheduleItem.objects.all(),
        "documents": Document.objects.filter(is_visible=True, page=Document.Page.TEACHING),
    }
    return render(request, "teaching/index.html", context)
