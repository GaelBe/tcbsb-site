from django.contrib import admin
from django.utils.html import format_html
from unfold.decorators import display

from apps.club.models import BoardMember, Partner, Price, PriceCategory
from apps.core.admin_base import BaseTabularInline, OrderedAdmin


@admin.register(BoardMember)
class BoardMemberAdmin(OrderedAdmin):
    list_display = ["thumbnail", "full_name", "role", "is_active"]
    list_display_links = ["thumbnail", "full_name"]
    list_editable = ["is_active"]
    search_fields = ["first_name", "last_name", "role"]

    @display(description="photo")
    def thumbnail(self, obj: BoardMember) -> str:
        if obj.photo:
            return format_html(
                '<img src="{}" alt="" style="width:40px;height:40px;object-fit:cover;border-radius:50%">',
                obj.photo.url,
            )
        return obj.initials

    @display(description="nom", ordering="last_name")
    def full_name(self, obj: BoardMember) -> str:
        return obj.full_name


class PriceInline(BaseTabularInline):
    model = Price
    fields = ["label", "detail", "amount", "order"]
    tab = False


@admin.register(PriceCategory)
class PriceCategoryAdmin(OrderedAdmin):
    list_display = ["name", "note", "price_count"]
    inlines = [PriceInline]

    @display(description="formules")
    def price_count(self, obj: PriceCategory) -> int:
        return obj.prices.count()


@admin.register(Partner)
class PartnerAdmin(OrderedAdmin):
    list_display = ["name", "url", "is_visible"]
    list_editable = ["is_visible"]
    search_fields = ["name"]
