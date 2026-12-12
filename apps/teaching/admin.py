from django.contrib import admin

from apps.core.admin_base import OrderedAdmin
from apps.teaching.models import Coach, ScheduleItem


@admin.register(Coach)
class CoachAdmin(OrderedAdmin):
    list_display = ["name", "title", "offers_private_lessons"]


@admin.register(ScheduleItem)
class ScheduleItemAdmin(OrderedAdmin):
    list_display = ["days", "hours", "audience", "note"]
