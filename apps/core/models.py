from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone

MAX_UPLOAD_MB = 5


def validate_file_size(file) -> None:
    if file and file.size > MAX_UPLOAD_MB * 1024 * 1024:
        raise ValidationError(f"Le fichier dépasse {MAX_UPLOAD_MB} Mo : réduisez-le avant l'envoi.")


class OrderedModel(models.Model):
    """Contenu dont l'ordre d'affichage est choisi par les modérateurs."""

    order = models.PositiveSmallIntegerField(
        "ordre", default=0, help_text="Les plus petits nombres s'affichent en premier."
    )

    class Meta:
        abstract = True
        ordering = ["order", "pk"]


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField("créé le", auto_now_add=True)
    updated_at = models.DateTimeField("modifié le", auto_now=True)

    class Meta:
        abstract = True


class ClubSettings(TimeStampedModel):
    """Informations générales du club : une seule fiche, éditée dans l'admin."""

    name = models.CharField("nom du club", max_length=120, default="Tennis Club Bourg-Saint-Bernard")
    short_name = models.CharField("nom court", max_length=30, default="TCBSB")
    tagline = models.CharField(
        "accroche", max_length=200, blank=True, help_text="Phrase affichée en haut de l'accueil."
    )
    season = models.CharField("saison en cours", max_length=20, blank=True, help_text="Par exemple : 2026/2027")
    logo = models.ImageField("logo", upload_to="club/", blank=True, validators=[validate_file_size])
    hero_image = models.ImageField(
        "image d'accueil",
        upload_to="club/",
        blank=True,
        validators=[validate_file_size],
        help_text="Grande photo en haut de la page d'accueil (format paysage).",
    )

    # Présentation
    about = models.TextField("présentation du club", blank=True)
    president_name = models.CharField("nom du président", max_length=120, blank=True)
    president_message = models.TextField("mot du président", blank=True)
    teaching_intro = models.TextField("présentation de l'école de tennis", blank=True)
    internships_info = models.TextField(
        "stages", blank=True, help_text="Informations sur les stages (vacances scolaires…)."
    )

    # Coordonnées
    address = models.CharField("adresse", max_length=200, blank=True)
    postal_code = models.CharField("code postal", max_length=10, blank=True)
    city = models.CharField("commune", max_length=100, blank=True)
    phone = models.CharField("téléphone", max_length=30, blank=True)
    phone_contact = models.CharField(
        "contact téléphonique", max_length=120, blank=True, help_text="Par exemple : Didier (président)"
    )
    email = models.EmailField("e-mail", blank=True)

    # Liens
    tenup_url = models.URLField("lien Ten'Up (réservation)", blank=True)
    fft_url = models.URLField("lien FFT", blank=True, default="https://www.fft.fr/")
    shop_url = models.URLField("lien de la boutique", blank=True)
    facebook_url = models.URLField("Facebook", blank=True)
    instagram_url = models.URLField("Instagram", blank=True)

    legal_notice = models.TextField(
        "mentions légales",
        blank=True,
        help_text="Éditeur du site, directeur de la publication, hébergeur (obligatoire).",
    )

    class Meta:
        verbose_name = "informations du club"
        verbose_name_plural = "informations du club"

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs) -> None:
        # Fiche unique : toujours la ligne n°1. Une instance neuve remplace la
        # fiche existante en conservant sa date de création.
        self.pk = 1
        if self.created_at is None:
            existing = ClubSettings.objects.filter(pk=1).values_list("created_at", flat=True).first()
            self.created_at = existing or timezone.now()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ValidationError("Les informations du club ne peuvent pas être supprimées.")

    @classmethod
    def load(cls) -> "ClubSettings":
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def full_address(self) -> str:
        return ", ".join(p for p in [self.address, f"{self.postal_code} {self.city}".strip()] if p)


class KeyFigure(OrderedModel):
    """Chiffre clé affiché sur l'accueil et la page du club (ex. « 150 adhérents »)."""

    value = models.CharField("valeur", max_length=20, help_text="Par exemple : 150")
    label = models.CharField("libellé", max_length=80, help_text="Par exemple : adhérents")
    is_visible = models.BooleanField("affiché", default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "chiffre clé"
        verbose_name_plural = "chiffres clés"

    def __str__(self) -> str:
        return f"{self.value} {self.label}"


class Document(OrderedModel, TimeStampedModel):
    """Fichier mis à disposition sur une page (fiche d'inscription, calendrier…)."""

    class Page(models.TextChoices):
        CLUB = "club", "Le club"
        TEACHING = "teaching", "Enseignement"
        COMPETITION = "competition", "Compétition"

    title = models.CharField("titre", max_length=150)
    page = models.CharField("page", max_length=20, choices=Page.choices, default=Page.CLUB)
    file = models.FileField(
        "fichier",
        upload_to="documents/",
        validators=[
            validate_file_size,
            FileExtensionValidator(["pdf", "jpg", "jpeg", "png", "webp", "docx", "xlsx"]),
        ],
    )
    description = models.CharField("description", max_length=250, blank=True)
    is_visible = models.BooleanField("affiché", default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "document"
        verbose_name_plural = "documents"

    def __str__(self) -> str:
        return self.title

    @property
    def is_image(self) -> bool:
        return self.file.name.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))


class ContactMessage(models.Model):
    """Message envoyé depuis le formulaire de contact du site."""

    name = models.CharField("nom", max_length=120)
    email = models.EmailField("e-mail")
    phone = models.CharField("téléphone", max_length=30, blank=True)
    subject = models.CharField("objet", max_length=150)
    message = models.TextField("message")
    created_at = models.DateTimeField("reçu le", auto_now_add=True)
    is_processed = models.BooleanField("traité", default=False)
    notes = models.TextField("notes internes", blank=True)

    class Meta:
        verbose_name = "message de contact"
        verbose_name_plural = "messages de contact"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.subject} ({self.name})"
