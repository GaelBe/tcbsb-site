"""Réglages des tests : proches de la production (DEBUG=false), sans dépendances externes."""

import os
import tempfile

os.environ["DJANGO_DEBUG"] = "false"
os.environ.setdefault("DJANGO_SECRET_KEY", "tests-only-not-secret")
os.environ.setdefault("DJANGO_ALLOWED_HOSTS", "testserver,localhost")
os.environ["DJANGO_SECURE_SSL_REDIRECT"] = "false"
os.environ["DJANGO_CONTACT_NOTIFY_EMAIL"] = ""

from config.settings import *  # noqa: E402,F403

# Pas de collectstatic avant les tests
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}
MEDIA_ROOT = tempfile.mkdtemp(prefix="tcbsb-media-")
STATIC_ROOT = tempfile.mkdtemp(prefix="tcbsb-static-")
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
