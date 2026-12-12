"""Rôle « Modérateurs » : droits sur le contenu du site, pas sur les comptes.

Les droits sont recalculés après chaque `migrate` (voir apps.py), donc un
nouveau modèle de contenu ajouté à CONTENT_APPS est automatiquement ouvert aux
modérateurs. Pour donner le rôle à quelqu'un : admin > Utilisateurs > cocher
« Statut équipe » et ajouter le groupe « Modérateurs ».
"""

from django.contrib.auth.models import Group, Permission

MODERATORS_GROUP = "Modérateurs"

# Applications dont les modérateurs gèrent tout le contenu (ajout, modification,
# suppression, consultation).
CONTENT_APPS = ["club", "news", "teaching", "competition"]

# Modèles de l'application core, avec les actions autorisées.
CORE_PERMISSIONS = {
    "keyfigure": ["add", "change", "delete", "view"],
    "document": ["add", "change", "delete", "view"],
    # La fiche du club existe toujours : ni ajout ni suppression.
    "clubsettings": ["change", "view"],
    # Les messages arrivent du site ; on peut les traiter et les supprimer (RGPD).
    "contactmessage": ["change", "delete", "view"],
}


def moderator_permissions():
    content = Permission.objects.filter(content_type__app_label__in=CONTENT_APPS)
    core_codenames = [f"{action}_{model}" for model, actions in CORE_PERMISSIONS.items() for action in actions]
    core = Permission.objects.filter(content_type__app_label="core", codename__in=core_codenames)
    return content | core


def sync_moderators_group() -> Group:
    group, _ = Group.objects.get_or_create(name=MODERATORS_GROUP)
    group.permissions.set(moderator_permissions())
    return group
