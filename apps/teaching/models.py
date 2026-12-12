from django.db import models

from apps.core.models import OrderedModel, validate_file_size


class Coach(OrderedModel):
    name = models.CharField("nom", max_length=120)
    title = models.CharField("qualification", max_length=150, blank=True, help_text="Par exemple : Diplômé d'État")
    bio = models.TextField("présentation", blank=True)
    photo = models.ImageField("photo", upload_to="enseignants/", blank=True, validators=[validate_file_size])
    offers_private_lessons = models.BooleanField("donne des cours particuliers", default=False)

    class Meta(OrderedModel.Meta):
        verbose_name = "enseignant"
        verbose_name_plural = "enseignants"

    def __str__(self) -> str:
        return self.name


class ScheduleItem(OrderedModel):
    """Créneau de l'école de tennis, en texte libre pour rester simple à saisir."""

    days = models.CharField("jour(s)", max_length=60, help_text="Par exemple : Du lundi au vendredi")
    hours = models.CharField("horaires", max_length=60, help_text="Par exemple : à partir de 17h")
    audience = models.CharField("public", max_length=100, help_text="Par exemple : enfants, ados et adultes")
    note = models.CharField("précision", max_length=200, blank=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "créneau de cours"
        verbose_name_plural = "créneaux de cours"

    def __str__(self) -> str:
        return f"{self.days} : {self.hours}"
