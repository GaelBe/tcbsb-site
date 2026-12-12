import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_GET

from apps.core.forms import ContactForm
from apps.core.models import KeyFigure
from apps.news.models import Article, Event
from apps.teaching.models import Coach

logger = logging.getLogger(__name__)


def home(request):
    context = {
        "key_figures": KeyFigure.objects.filter(is_visible=True),
        "articles": Article.objects.published()[:3],
        "events": Event.objects.filter(start_date__gte=timezone.localdate())[:4],
        "coach": Coach.objects.first(),
    }
    return render(request, "core/home.html", context)


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        if not form.is_spam():
            message = form.save()
            _notify_club(message)
        messages.success(request, "Merci, votre message a bien été envoyé. Nous revenons vers vous rapidement.")
        return redirect("core:contact")
    return render(request, "core/contact.html", {"form": form})


def _notify_club(message) -> None:
    if not settings.CONTACT_NOTIFY_EMAIL:
        return
    try:
        send_mail(
            subject=f"[Site TCBSB] {message.subject}",
            message=(f"De : {message.name} <{message.email}>\nTéléphone : {message.phone or '—'}\n\n{message.message}"),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_NOTIFY_EMAIL],
        )
    except Exception:
        # Le message est déjà enregistré dans l'admin : l'échec d'envoi ne doit
        # pas faire échouer le formulaire pour le visiteur.
        logger.exception("Échec de l'envoi de la notification de contact %s", message.pk)


def legal(request):
    return render(request, "core/legal.html")


@require_GET
def robots_txt(request):
    lines = [
        "User-agent: *",
        "Disallow: /admin/",
        f"Sitemap: {request.build_absolute_uri('/sitemap.xml')}",
    ]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain")
