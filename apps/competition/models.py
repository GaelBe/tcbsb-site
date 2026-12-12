from django.db import models

from apps.core.models import OrderedModel


class Team(OrderedModel):
    class Category(models.TextChoices):
        MEN = "men", "Hommes"
        WOMEN = "women", "Femmes"
        YOUTH = "youth", "Jeunes"

    name = models.CharField("nom", max_length=80, help_text="Par exemple : Hommes 1, Jeunes 13/14 ans")
    category = models.CharField("catégorie", max_length=10, choices=Category.choices)
    captain = models.CharField("capitaine", max_length=120, blank=True)
    is_active = models.BooleanField("affichée", default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "équipe"
        verbose_name_plural = "équipes et résultats"

    def __str__(self) -> str:
        return self.name


class TeamResult(OrderedModel):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="results", verbose_name="équipe")
    competition = models.CharField("compétition", max_length=120, help_text="Par exemple : Challenge Laffont")
    season = models.CharField("saison", max_length=20, blank=True, help_text="Par exemple : 2025/2026")
    result = models.CharField("résultat", max_length=120, blank=True, help_text="Par exemple : 2e de poule")
    is_win = models.BooleanField("victoire", default=False, help_text="Mis en valeur sur le site.")

    class Meta(OrderedModel.Meta):
        verbose_name = "résultat"
        verbose_name_plural = "résultats"

    def __str__(self) -> str:
        return f"{self.team} : {self.competition}"


class Tournament(OrderedModel):
    name = models.CharField("nom", max_length=120)
    period = models.CharField(
        "période", max_length=120, blank=True, help_text="Par exemple : octobre 2024 → avril 2025"
    )
    description = models.TextField("description", blank=True)
    is_visible = models.BooleanField("affiché", default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "tournoi"
        verbose_name_plural = "tournois"

    def __str__(self) -> str:
        return self.name


class TournamentResult(OrderedModel):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name="results", verbose_name="tournoi")
    category = models.CharField("tableau", max_length=80, help_text="Par exemple : Dames 4e série")
    winner = models.CharField("vainqueur", max_length=120, blank=True)
    finalist = models.CharField("finaliste", max_length=120, blank=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "résultat de tournoi"
        verbose_name_plural = "résultats du tournoi"

    def __str__(self) -> str:
        return f"{self.tournament} : {self.category}"
