from django.db import models

from apps.core.models import OrderedModel, validate_file_size


class BoardMember(OrderedModel):
    first_name = models.CharField("prénom", max_length=60)
    last_name = models.CharField("nom", max_length=60)
    role = models.CharField("fonction", max_length=80, help_text="Par exemple : Président, Trésorier…")
    photo = models.ImageField("photo", upload_to="bureau/", blank=True, validators=[validate_file_size])
    is_active = models.BooleanField("affiché", default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "membre du bureau"
        verbose_name_plural = "membres du bureau"

    def __str__(self) -> str:
        return f"{self.full_name} ({self.role})"

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    @property
    def initials(self) -> str:
        return f"{self.first_name[:1]}{self.last_name[:1]}".upper()


class PriceCategory(OrderedModel):
    name = models.CharField("nom", max_length=100, help_text="Par exemple : Formules jeunes")
    note = models.CharField("précision", max_length=200, blank=True, help_text="Par exemple : licence FFT incluse")

    class Meta(OrderedModel.Meta):
        verbose_name = "catégorie de tarifs"
        verbose_name_plural = "tarifs"

    def __str__(self) -> str:
        return self.name


class Price(OrderedModel):
    category = models.ForeignKey(
        PriceCategory, on_delete=models.CASCADE, related_name="prices", verbose_name="catégorie"
    )
    label = models.CharField("formule", max_length=120)
    detail = models.CharField("détail", max_length=200, blank=True, help_text="Par exemple : 1 h × 30 semaines")
    amount = models.DecimalField("prix (€)", max_digits=7, decimal_places=2)

    class Meta(OrderedModel.Meta):
        verbose_name = "tarif"
        verbose_name_plural = "tarifs"

    def __str__(self) -> str:
        return f"{self.label} : {self.amount} €"


class Partner(OrderedModel):
    name = models.CharField("nom", max_length=120)
    logo = models.ImageField("logo", upload_to="partenaires/", blank=True, validators=[validate_file_size])
    url = models.URLField("site web", blank=True)
    is_visible = models.BooleanField("affiché", default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "partenaire"
        verbose_name_plural = "partenaires"

    def __str__(self) -> str:
        return self.name
