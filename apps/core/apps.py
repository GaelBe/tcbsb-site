from django.apps import AppConfig
from django.db.models.signals import post_migrate


def _sync_roles(sender, **kwargs) -> None:
    from apps.core.roles import sync_moderators_group

    sync_moderators_group()


class CoreConfig(AppConfig):
    name = "apps.core"
    verbose_name = "Site et contact"

    def ready(self) -> None:
        # Après chaque migrate (les permissions sont créées par post_migrate,
        # d'où le branchement sur ce même signal, émis une fois par application ;
        # la synchronisation est idempotente).
        post_migrate.connect(_sync_roles, dispatch_uid="core.sync_moderators_group")
