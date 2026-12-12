import pytest
from django.contrib import admin
from django.contrib.auth.models import Group
from django.urls import reverse

from apps.core.models import ClubSettings, ContactMessage
from apps.core.roles import MODERATORS_GROUP, sync_moderators_group

CONTENT_MODELS = [
    "news.article",
    "news.event",
    "club.boardmember",
    "club.pricecategory",
    "club.partner",
    "core.keyfigure",
    "core.document",
    "teaching.coach",
    "teaching.scheduleitem",
    "competition.team",
    "competition.tournament",
]


def _url(model: str, action: str) -> str:
    app_label, model_name = model.split(".")
    return reverse(f"admin:{app_label}_{model_name}_{action}")


@pytest.mark.parametrize("model_admin", list(admin.site._registry.values()), ids=lambda m: m.model._meta.label)
def test_every_admin_page_loads_for_superuser(admin_client_, seeded, model_admin):
    opts = model_admin.model._meta
    changelist = admin_client_.get(reverse(f"admin:{opts.app_label}_{opts.model_name}_changelist"), follow=True)
    assert changelist.status_code == 200
    obj = model_admin.model.objects.first()
    if obj is not None:
        change = admin_client_.get(reverse(f"admin:{opts.app_label}_{opts.model_name}_change", args=[obj.pk]))
        assert change.status_code == 200


def test_admin_dashboard(admin_client_):
    assert admin_client_.get(reverse("admin:index")).status_code == 200


@pytest.mark.parametrize("model", CONTENT_MODELS)
def test_moderator_manages_content(moderator_client, model):
    assert moderator_client.get(_url(model, "changelist")).status_code == 200
    assert moderator_client.get(_url(model, "add")).status_code == 200


@pytest.mark.parametrize("model", ["auth.user", "auth.group"])
def test_moderator_cannot_manage_accounts(moderator_client, model):
    assert moderator_client.get(_url(model, "changelist")).status_code == 403


def test_moderator_edits_club_settings_but_cannot_delete(moderator, moderator_client):
    ClubSettings.load()
    assert moderator.has_perm("core.change_clubsettings")
    assert not moderator.has_perm("core.delete_clubsettings")
    assert moderator_client.get(_url("core.clubsettings", "changelist"), follow=True).status_code == 200


def test_moderator_handles_contact_messages_but_cannot_create_them(moderator, moderator_client):
    ContactMessage.objects.create(name="A", email="a@example.org", subject="S", message="M")
    assert moderator.has_perm("core.change_contactmessage")
    assert moderator_client.get(_url("core.contactmessage", "changelist")).status_code == 200
    assert moderator_client.get(_url("core.contactmessage", "add")).status_code == 403


def test_moderators_group_sync_is_idempotent(db):
    first = set(sync_moderators_group().permissions.values_list("codename", flat=True))
    second = set(sync_moderators_group().permissions.values_list("codename", flat=True))
    assert first == second
    assert Group.objects.filter(name=MODERATORS_GROUP).count() == 1
    assert not any(code.endswith(("_user", "_group", "_permission")) for code in first)


def test_article_author_set_on_creation(moderator, moderator_client):
    from apps.news.models import Article

    moderator_client.post(
        _url("news.article", "add"),
        {"title": "Nouvelle", "status": "draft", "published_at_0": "01/01/2027", "published_at_1": "10:00:00"},
    )
    article = Article.objects.get(title="Nouvelle")
    assert article.author == moderator
    assert article.slug == "nouvelle"
