from django.contrib import admin, messages
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group, User
from django.http import HttpResponseRedirect
from django.urls import reverse
from unfold.decorators import action, display
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm

from apps.core.admin_base import BaseAdmin, OrderedAdmin
from apps.core.models import ClubSettings, ContactMessage, Document, KeyFigure

# --- Comptes : mêmes écrans que Django, au style Unfold ----------------------

admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin, BaseAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm
    list_display = ["username", "first_name", "last_name", "email", "is_staff", "groups_list"]
    list_filter = ["is_staff", "is_superuser", "is_active", "groups"]

    @display(description="groupes")
    def groups_list(self, obj: User) -> str:
        return ", ".join(g.name for g in obj.groups.all()) or "—"

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("groups")


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, BaseAdmin):
    pass


# --- Contenu ------------------------------------------------------------------


@admin.register(ClubSettings)
class ClubSettingsAdmin(BaseAdmin):
    """Fiche unique : la liste renvoie directement vers le formulaire."""

    fieldsets = [
        (
            "Identité",
            {
                "classes": ["tab"],
                "fields": ["name", "short_name", "tagline", "season", "logo", "hero_image"],
            },
        ),
        (
            "Présentation",
            {
                "classes": ["tab"],
                "fields": [
                    "about",
                    "president_name",
                    "president_message",
                    "teaching_intro",
                    "internships_info",
                ],
            },
        ),
        (
            "Coordonnées",
            {
                "classes": ["tab"],
                "fields": ["address", "postal_code", "city", "phone", "phone_contact", "email"],
            },
        ),
        (
            "Liens",
            {
                "classes": ["tab"],
                "fields": ["tenup_url", "fft_url", "shop_url", "facebook_url", "instagram_url"],
            },
        ),
        ("Mentions légales", {"classes": ["tab"], "fields": ["legal_notice"]}),
    ]

    def has_add_permission(self, request) -> bool:
        return False

    def has_delete_permission(self, request, obj=None) -> bool:
        return False

    def changelist_view(self, request, extra_context=None):
        obj = ClubSettings.load()
        return HttpResponseRedirect(reverse("admin:core_clubsettings_change", args=[obj.pk]))


@admin.register(KeyFigure)
class KeyFigureAdmin(OrderedAdmin):
    list_display = ["value", "label", "is_visible"]
    list_editable = ["is_visible"]


@admin.register(Document)
class DocumentAdmin(OrderedAdmin):
    list_display = ["title", "page", "file", "is_visible", "updated_at"]
    list_filter = ["page", "is_visible"]
    list_editable = ["is_visible"]
    search_fields = ["title", "description"]


@admin.register(ContactMessage)
class ContactMessageAdmin(BaseAdmin):
    list_display = ["subject", "name", "email", "created_at", "processed_badge"]
    list_filter = ["is_processed", "created_at"]
    search_fields = ["name", "email", "subject", "message"]
    readonly_fields = ["name", "email", "phone", "subject", "message", "created_at"]
    fields = readonly_fields + ["is_processed", "notes"]
    date_hierarchy = "created_at"
    actions = ["mark_processed"]

    @display(
        description="statut",
        label={"Traité": "success", "À traiter": "warning"},
        ordering="is_processed",
    )
    def processed_badge(self, obj: ContactMessage) -> str:
        return "Traité" if obj.is_processed else "À traiter"

    @action(description="Marquer comme traité", permissions=["change"])
    def mark_processed(self, request, queryset):
        count = queryset.update(is_processed=True)
        self.message_user(request, f"{count} message(s) marqué(s) comme traité(s).", messages.SUCCESS)

    def has_add_permission(self, request) -> bool:
        return False
