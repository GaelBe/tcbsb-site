from django.contrib import admin, messages
from django.utils import timezone
from unfold.decorators import action, display

from apps.core.admin_base import BaseAdmin
from apps.news.models import Article, Event


@admin.register(Article)
class ArticleAdmin(BaseAdmin):
    list_display = ["title", "status_badge", "published_at", "is_pinned", "author"]
    list_filter = ["status", "is_pinned", "published_at"]
    search_fields = ["title", "summary", "body"]
    prepopulated_fields = {"slug": ["title"]}
    date_hierarchy = "published_at"
    actions = ["publish", "unpublish"]
    fieldsets = [
        (None, {"fields": ["title", "summary", "body"]}),
        ("Image", {"fields": ["image", "image_alt"]}),
        ("Publication", {"fields": ["status", "published_at", "is_pinned", "slug"]}),
    ]

    @display(
        description="statut",
        label={"Publié": "success", "Brouillon": "info", "Programmé": "warning"},
        ordering="status",
    )
    def status_badge(self, obj: Article) -> str:
        if obj.status == Article.Status.PUBLISHED and obj.published_at > timezone.now():
            return "Programmé"
        return obj.get_status_display()

    @action(description="Publier", permissions=["change"])
    def publish(self, request, queryset):
        count = queryset.update(status=Article.Status.PUBLISHED)
        self.message_user(request, f"{count} actualité(s) publiée(s).", messages.SUCCESS)

    @action(description="Repasser en brouillon", permissions=["change"])
    def unpublish(self, request, queryset):
        count = queryset.update(status=Article.Status.DRAFT)
        self.message_user(request, f"{count} actualité(s) repassée(s) en brouillon.", messages.SUCCESS)

    def save_model(self, request, obj, form, change) -> None:
        if not obj.author_id:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(Event)
class EventAdmin(BaseAdmin):
    list_display = ["title", "start_date", "time_info", "location"]
    list_filter = ["start_date"]
    search_fields = ["title", "description", "location"]
    date_hierarchy = "start_date"
