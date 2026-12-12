import pytest
from django.core.exceptions import ValidationError
from django.core.management import CommandError, call_command

from apps.club.models import BoardMember
from apps.core.models import ClubSettings
from apps.news.models import Article


def test_club_settings_is_a_singleton(db):
    ClubSettings(name="A").save()
    ClubSettings(name="B").save()
    assert ClubSettings.objects.count() == 1
    assert ClubSettings.load().name == "B"
    with pytest.raises(ValidationError):
        ClubSettings.load().delete()


def test_article_slugs_are_unique(db):
    a = Article.objects.create(title="Fête du tennis")
    b = Article.objects.create(title="Fête du tennis")
    assert a.slug == "fete-du-tennis"
    assert b.slug == "fete-du-tennis-2"


def test_seed_content_is_idempotent(db):
    call_command("seed_content", verbosity=0)
    count = BoardMember.objects.count()
    call_command("seed_content", verbosity=0)
    assert BoardMember.objects.count() == count == 7
    call_command("seed_content", "--reset", verbosity=0)
    assert BoardMember.objects.count() == 7


def test_demo_users_refused_outside_debug(db):
    with pytest.raises(CommandError):
        call_command("seed_content", "--demo-users", verbosity=0)
