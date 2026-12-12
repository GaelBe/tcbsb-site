"""Configuration de l'interface d'administration (Unfold).

La barre latérale est organisée par page du site, pour que les modérateurs
retrouvent le contenu là où il apparaît. Chaque entrée n'est affichée qu'aux
utilisateurs qui ont le droit de consulter le modèle correspondant.
"""

from django.templatetags.static import static
from django.urls import reverse_lazy


def _can_view(app_label: str, model: str):
    def check(request) -> bool:
        return request.user.has_perm(f"{app_label}.view_{model}")

    return check


def _item(title: str, icon: str, app_label: str, model: str) -> dict:
    return {
        "title": title,
        "icon": icon,
        "link": reverse_lazy(f"admin:{app_label}_{model}_changelist"),
        "permission": _can_view(app_label, model),
    }


UNFOLD = {
    "SITE_TITLE": "TC Bourg-Saint-Bernard",
    "SITE_HEADER": "TC Bourg-Saint-Bernard",
    "SITE_SUBHEADER": "Administration du site",
    "SITE_URL": "/",
    "SITE_SYMBOL": "sports_tennis",
    "SITE_FAVICONS": [
        {"rel": "icon", "type": "image/svg+xml", "href": lambda request: static("img/favicon.svg")},
    ],
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "SHOW_BACK_BUTTON": True,
    "ENVIRONMENT": "apps.core.admin_helpers.environment_callback",
    # Bleu marine du club ; l'orange terre battue est réservé au site public.
    "COLORS": {
        "primary": {
            "50": "oklch(97% .014 255)",
            "100": "oklch(93.2% .032 255)",
            "200": "oklch(88.2% .059 254)",
            "300": "oklch(80.9% .105 251)",
            "400": "oklch(70.7% .165 254)",
            "500": "oklch(62.3% .188 259)",
            "600": "oklch(54.6% .215 262)",
            "700": "oklch(48.8% .217 264)",
            "800": "oklch(42.4% .181 265)",
            "900": "oklch(37.9% .138 265)",
            "950": "oklch(28.2% .091 267)",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "title": "Tableau de bord",
                "items": [
                    {
                        "title": "Accueil de l'admin",
                        "icon": "dashboard",
                        "link": reverse_lazy("admin:index"),
                    },
                    {
                        "title": "Messages de contact",
                        "icon": "mail",
                        "link": reverse_lazy("admin:core_contactmessage_changelist"),
                        "permission": _can_view("core", "contactmessage"),
                        "badge": "apps.core.admin_helpers.unread_messages_badge",
                    },
                ],
            },
            {
                "title": "Vie du club",
                "separator": True,
                "items": [
                    _item("Actualités", "newspaper", "news", "article"),
                    _item("Agenda", "event", "news", "event"),
                ],
            },
            {
                "title": "Le club",
                "separator": True,
                "items": [
                    _item("Informations du club", "info", "core", "clubsettings"),
                    _item("Chiffres clés", "bar_chart", "core", "keyfigure"),
                    _item("Membres du bureau", "groups", "club", "boardmember"),
                    _item("Tarifs", "euro", "club", "pricecategory"),
                    _item("Partenaires", "handshake", "club", "partner"),
                    _item("Documents", "description", "core", "document"),
                ],
            },
            {
                "title": "Enseignement",
                "separator": True,
                "items": [
                    _item("Enseignants", "school", "teaching", "coach"),
                    _item("Créneaux de cours", "schedule", "teaching", "scheduleitem"),
                ],
            },
            {
                "title": "Compétition",
                "separator": True,
                "items": [
                    _item("Équipes et résultats", "emoji_events", "competition", "team"),
                    _item("Tournois", "trophy", "competition", "tournament"),
                ],
            },
            {
                "title": "Comptes",
                "separator": True,
                "items": [
                    _item("Utilisateurs", "person", "auth", "user"),
                    _item("Groupes et droits", "admin_panel_settings", "auth", "group"),
                ],
            },
        ],
    },
}
