from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify

from apps.core.models import TimeStampedModel, validate_file_size


class ArticleQuerySet(models.QuerySet):
    def published(self):
        return self.filter(status=Article.Status.PUBLISHED, published_at__lte=timezone.now())


class Article(TimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Brouillon"
        PUBLISHED = "published", "Publié"

    title = models.CharField("titre", max_length=150)
    slug = models.SlugField("adresse", max_length=170, unique=True, blank=True)
    summary = models.CharField(
        "résumé", max_length=300, blank=True, help_text="Une ou deux phrases affichées dans la liste."
    )
    body = models.TextField("texte", blank=True)
    image = models.ImageField("image", upload_to="actualites/", blank=True, validators=[validate_file_size])
    image_alt = models.CharField(
        "description de l'image",
        max_length=200,
        blank=True,
        help_text="Ce que montre l'image, pour les personnes malvoyantes.",
    )
    status = models.CharField("statut", max_length=10, choices=Status.choices, default=Status.DRAFT)
    published_at = models.DateTimeField(
        "date de publication",
        default=timezone.now,
        help_text="Une date future programme la publication.",
    )
    is_pinned = models.BooleanField("épinglé", default=False, help_text="Reste en tête de liste.")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        editable=False,
        verbose_name="auteur",
    )

    objects = ArticleQuerySet.as_manager()

    class Meta:
        verbose_name = "actualité"
        verbose_name_plural = "actualités"
        ordering = ["-is_pinned", "-published_at"]

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            base = slugify(self.title)[:150] or "actualite"
            slug, n = base, 2
            while Article.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug, n = f"{base}-{n}", n + 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self) -> str:
        return reverse("news:detail", args=[self.slug])

    @property
    def excerpt(self) -> str:
        return self.summary or self.body[:200]


class Event(TimeStampedModel):
    title = models.CharField("titre", max_length=150)
    start_date = models.DateField("date")
    end_date = models.DateField("date de fin", null=True, blank=True)
    time_info = models.CharField("horaires", max_length=60, blank=True, help_text="Par exemple : 14h–18h")
    location = models.CharField("lieu", max_length=150, blank=True)
    description = models.TextField("description", blank=True)

    class Meta:
        verbose_name = "événement"
        verbose_name_plural = "agenda"
        ordering = ["start_date"]

    def __str__(self) -> str:
        return f"{self.title} ({self.start_date:%d/%m/%Y})"
