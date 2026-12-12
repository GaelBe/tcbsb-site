"""Classes d'admin communes à toutes les applications du site."""

from unfold.admin import ModelAdmin, StackedInline, TabularInline


class BaseAdmin(ModelAdmin):
    # Prévient le modérateur s'il quitte une page sans enregistrer.
    warn_unsaved_form = True
    compressed_fields = True
    list_filter_submit = True


class OrderedAdmin(BaseAdmin):
    """Liste réordonnable par glisser-déposer (champ `order`)."""

    ordering_field = "order"
    hide_ordering_field = True
    list_per_page = 100


class BaseTabularInline(TabularInline):
    extra = 0
    tab = True


class BaseStackedInline(StackedInline):
    extra = 0
    tab = True
