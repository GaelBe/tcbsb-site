from django.db.models import Prefetch
from django.shortcuts import render

from apps.club.models import BoardMember, Partner, Price, PriceCategory
from apps.core.models import Document, KeyFigure


def index(request):
    context = {
        "key_figures": KeyFigure.objects.filter(is_visible=True),
        "board": BoardMember.objects.filter(is_active=True),
        "price_categories": PriceCategory.objects.prefetch_related(
            Prefetch("prices", queryset=Price.objects.order_by("order", "pk"))
        ),
        "partners": Partner.objects.filter(is_visible=True),
        "documents": Document.objects.filter(is_visible=True, page=Document.Page.CLUB),
    }
    return render(request, "club/index.html", context)
