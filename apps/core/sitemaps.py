from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.news.models import Article


class StaticSitemap(Sitemap):
    changefreq = "weekly"

    def items(self) -> list[str]:
        return [
            "core:home",
            "club:index",
            "news:index",
            "teaching:index",
            "competition:index",
            "core:contact",
        ]

    def location(self, item: str) -> str:
        return reverse(item)


class ArticleSitemap(Sitemap):
    changefreq = "monthly"

    def items(self):
        return Article.objects.published()

    def lastmod(self, obj: Article):
        return obj.updated_at


sitemaps = {"pages": StaticSitemap, "articles": ArticleSitemap}
