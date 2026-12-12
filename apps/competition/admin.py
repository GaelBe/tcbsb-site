from django.contrib import admin
from unfold.decorators import display

from apps.competition.models import Team, TeamResult, Tournament, TournamentResult
from apps.core.admin_base import BaseTabularInline, OrderedAdmin


class TeamResultInline(BaseTabularInline):
    model = TeamResult
    fields = ["competition", "season", "result", "is_win", "order"]
    tab = False


@admin.register(Team)
class TeamAdmin(OrderedAdmin):
    list_display = ["name", "category", "captain", "result_count", "is_active"]
    list_filter = ["category", "is_active"]
    list_editable = ["is_active"]
    inlines = [TeamResultInline]

    @display(description="résultats")
    def result_count(self, obj: Team) -> int:
        return obj.results.count()


class TournamentResultInline(BaseTabularInline):
    model = TournamentResult
    fields = ["category", "winner", "finalist", "order"]
    tab = False


@admin.register(Tournament)
class TournamentAdmin(OrderedAdmin):
    list_display = ["name", "period", "is_visible"]
    list_editable = ["is_visible"]
    inlines = [TournamentResultInline]
