"""Fonctions appelées par la configuration Unfold (config/unfold.py)."""

from django.conf import settings

from apps.core.models import ContactMessage


def environment_callback(request):
    """Bandeau d'environnement en haut de l'admin, pour ne pas confondre dev et prod."""
    if settings.DEBUG:
        return ["Développement", "warning"]
    return None


def unread_messages_badge(request) -> str:
    count = ContactMessage.objects.filter(is_processed=False).count()
    return str(count) if count else ""
