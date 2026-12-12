from apps.core.models import ClubSettings

NAVIGATION = [
    ("core:home", "Accueil"),
    ("club:index", "Le club"),
    ("news:index", "Vie du club"),
    ("teaching:index", "Enseignement"),
    ("competition:index", "Compétition"),
    ("core:contact", "Contact"),
]


def club(request) -> dict:
    """Rend les informations du club et le menu disponibles dans tous les gabarits."""
    return {"club": ClubSettings.load(), "navigation": NAVIGATION}
