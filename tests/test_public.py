from datetime import timedelta

import pytest
from django.core import mail
from django.urls import reverse
from django.utils import timezone

from apps.core.models import ContactMessage
from apps.news.models import Article

PAGES = ["core:home", "club:index", "news:index", "teaching:index", "competition:index", "core:contact", "core:legal"]


@pytest.mark.parametrize("name", PAGES)
def test_page_ok_with_content(client, seeded, name):
    assert client.get(reverse(name)).status_code == 200


@pytest.mark.parametrize("name", PAGES)
def test_page_ok_when_empty(client, db, name):
    """Un site sans contenu (première installation) ne doit pas planter."""
    assert client.get(reverse(name)).status_code == 200


def test_home_shows_club_content(client, seeded):
    html = client.get("/").content.decode()
    assert "Tennis Club Bourg-Saint-Bernard" in html
    assert "Forum des associations" in html
    assert "tenup.fft.fr" in html


def test_published_article_visible(client, seeded):
    article = Article.objects.published().first()
    response = client.get(article.get_absolute_url())
    assert response.status_code == 200
    assert article.title in response.content.decode()


def test_draft_article_hidden(client, seeded):
    draft = Article.objects.filter(status=Article.Status.DRAFT).first()
    assert client.get(draft.get_absolute_url()).status_code == 404
    assert draft.title not in client.get(reverse("news:index")).content.decode()


def test_scheduled_article_hidden_until_date(client, db):
    article = Article.objects.create(
        title="Programmé", status=Article.Status.PUBLISHED, published_at=timezone.now() + timedelta(days=1)
    )
    assert client.get(article.get_absolute_url()).status_code == 404


@pytest.mark.parametrize(
    ("old", "new"),
    [("/index.html", "/"), ("/mon_club.html", "/le-club/"), ("/la_vie_du_club.html", "/vie-du-club/")],
)
def test_legacy_urls_redirect_permanently(client, db, old, new):
    response = client.get(old)
    assert response.status_code == 301
    assert response["Location"] == new


def test_sitemap_and_robots(client, seeded):
    assert client.get("/sitemap.xml").status_code == 200
    robots = client.get("/robots.txt").content.decode()
    assert "Disallow: /admin/" in robots


CONTACT = {
    "name": "Alice",
    "email": "alice@example.org",
    "subject": "Inscription",
    "message": "Bonjour",
    "consent": "on",
}


def test_contact_form_saves_message(client, db):
    response = client.post(reverse("core:contact"), CONTACT, follow=True)
    assert response.status_code == 200
    assert ContactMessage.objects.filter(email="alice@example.org", is_processed=False).exists()


def test_contact_form_requires_consent(client, db):
    data = {k: v for k, v in CONTACT.items() if k != "consent"}
    client.post(reverse("core:contact"), data)
    assert not ContactMessage.objects.exists()


def test_contact_honeypot_drops_spam(client, db):
    client.post(reverse("core:contact"), {**CONTACT, "website": "http://spam"}, follow=True)
    assert not ContactMessage.objects.exists()


def test_contact_notifies_club_when_configured(client, db, settings):
    settings.CONTACT_NOTIFY_EMAIL = "club@example.org"
    client.post(reverse("core:contact"), CONTACT)
    assert len(mail.outbox) == 1
    assert mail.outbox[0].to == ["club@example.org"]
