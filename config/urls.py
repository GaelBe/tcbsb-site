from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path, re_path
from django.views.static import serve

from apps.core.sitemaps import sitemaps

admin.site.site_header = "TC Bourg-Saint-Bernard"
admin.site.site_title = "Administration TCBSB"
admin.site.index_title = "Tableau de bord"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("", include("apps.core.urls")),
    path("le-club/", include("apps.club.urls")),
    path("vie-du-club/", include("apps.news.urls")),
    path("enseignement/", include("apps.teaching.urls")),
    path("competition/", include("apps.competition.urls")),
]

if settings.SERVE_MEDIA:
    urlpatterns += [
        re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
    ]
