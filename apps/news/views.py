from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from apps.news.models import Article, Event


def index(request):
    page = Paginator(Article.objects.published(), 9).get_page(request.GET.get("page"))
    events = Event.objects.filter(start_date__gte=timezone.localdate())
    return render(request, "news/index.html", {"page": page, "events": events})


def detail(request, slug: str):
    article = get_object_or_404(Article.objects.published(), slug=slug)
    others = Article.objects.published().exclude(pk=article.pk)[:3]
    return render(request, "news/detail.html", {"article": article, "others": others})
