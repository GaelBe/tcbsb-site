"""Reprise du contenu du site statique actuel (bourgsaintbernard-tc.fr, décembre 2026).

Les textes sont repris tels quels ou résumés ; les points contradictoires du
site actuel sont signalés dans docs/AUDIT.md et doivent être relus par le club.

    python manage.py seed_content            # ne fait rien si du contenu existe déjà
    python manage.py seed_content --reset    # efface puis recharge le contenu
    python manage.py seed_content --demo-users   # + comptes de démo (DEBUG uniquement)
"""

import secrets
from datetime import date, datetime
from decimal import Decimal

from django.conf import settings
from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from apps.club.models import BoardMember, Partner, PriceCategory
from apps.competition.models import Team, Tournament
from apps.core.models import ClubSettings, KeyFigure
from apps.core.roles import MODERATORS_GROUP, sync_moderators_group
from apps.news.models import Article, Event
from apps.teaching.models import Coach, ScheduleItem

CONTENT_MODELS = [KeyFigure, BoardMember, PriceCategory, Partner, Article, Event, Coach, ScheduleItem, Team, Tournament]


def aware(y: int, m: int, d: int) -> datetime:
    return timezone.make_aware(datetime(y, m, d, 9, 0))


class Command(BaseCommand):
    help = "Charge le contenu repris du site actuel du club."

    def add_arguments(self, parser):
        parser.add_argument("--reset", action="store_true", help="Efface le contenu existant avant.")
        parser.add_argument("--demo-users", action="store_true", help="Crée les comptes admin et moderateur (DEBUG).")

    @transaction.atomic
    def handle(self, *args, reset: bool, demo_users: bool, **options):
        if reset:
            for model in CONTENT_MODELS:
                model.objects.all().delete()
        if Article.objects.exists() or BoardMember.objects.exists():
            self.stdout.write("Du contenu existe déjà : rien à faire (utilisez --reset).")
        else:
            self._club()
            self._club_page()
            self._news()
            self._teaching()
            self._competition()
            self.stdout.write(self.style.SUCCESS("Contenu du site chargé."))
        if demo_users:
            self._demo_users()

    def _club(self) -> None:
        club = ClubSettings.load()
        club.name = "Tennis Club Bourg-Saint-Bernard"
        club.short_name = "TCBSB"
        club.tagline = "Un club familial pour jouer, apprendre et progresser, dès 4 ans."
        club.season = "2026/2027"
        club.about = (
            "Créé en 1985, le Tennis Club de Bourg-Saint-Bernard accueille petits et grands "
            "sur un court extérieur et un court couvert, tous deux éclairés, avec un club-house.\n\n"
            "Le club compte une école de tennis encadrée par un enseignant diplômé d'État, des "
            "équipes hommes, femmes et jeunes engagées en championnat, et de nombreuses "
            "animations tout au long de la saison."
        )
        club.president_name = "Didier Metche"
        club.president_message = (
            "La saison 2025/2026 a battu tous les records : jamais le club n'avait compté autant "
            "d'adhérents ni d'élèves à l'école de tennis. 13 équipes ont été engagées en "
            "compétition, plusieurs de nos ados ont accédé à la 3e série et nos filles ont "
            "remporté en 2025 leur première victoire, en Coupe Courtès.\n\n"
            "Merci à tous les bénévoles qui font vivre le club, et à Stéphane, notre entraîneur."
        )
        club.teaching_intro = (
            "L'école de tennis accueille enfants, ados et adultes, du débutant au compétiteur, "
            "avec des cours collectifs d'1 h ou 1 h 30 par semaine pendant 30 semaines."
        )
        club.internships_info = "Des stages de tennis sont proposés la première semaine de chaque vacances scolaires."
        club.address = "Chemin de la Fontaine de la Pierre"
        club.postal_code = "31570"
        club.city = "Bourg-Saint-Bernard"
        club.phone = "06 88 06 33 89"
        club.phone_contact = "Didier Metche, président"
        club.email = "tc.bourgsaintbernard@fft.fr"
        club.tenup_url = "https://tenup.fft.fr/club/60310553"
        club.fft_url = "https://www.fft.fr/"
        club.facebook_url = "https://www.facebook.com/TCBourgSaintBernard"
        club.instagram_url = "https://www.instagram.com/tc.bsb/"
        club.legal_notice = (
            "Éditeur : Tennis Club de Bourg-Saint-Bernard, association loi 1901, "
            "Chemin de la Fontaine de la Pierre, 31570 Bourg-Saint-Bernard.\n"
            "Directeur de la publication : le président du club.\n"
            "Hébergeur : [à compléter].\n\n"
            "Données personnelles : les informations envoyées par le formulaire de contact "
            "servent uniquement à répondre à votre demande et sont supprimées une fois traitées. "
            "Vous pouvez demander leur suppression à tout moment par e-mail."
        )
        club.save()

    def _club_page(self) -> None:
        for i, (value, label) in enumerate(
            [
                ("1985", "année de création"),
                ("150", "adhérents"),
                ("137", "élèves à l'école de tennis"),
                ("13", "équipes en compétition"),
                ("2", "courts éclairés"),
            ]
        ):
            KeyFigure.objects.create(value=value, label=label, order=i)

        board = [
            ("Didier", "Metche", "Président"),
            ("Xavier", "Brabant", "Président adjoint"),
            ("David", "Metche", "Secrétaire"),
            ("Audrey", "Peyre", "Secrétaire adjointe"),
            ("Zied", "Belkhodja", "Trésorier"),
            ("Aurélien", "Lorblanches", "Trésorier adjoint"),
            ("Sandrine", "De Boussiers", "Membre du bureau"),
        ]
        for i, (first, last, role) in enumerate(board):
            BoardMember.objects.create(first_name=first, last_name=last, role=role, order=i)

        prices = [
            (
                "Formules jeunes",
                "Licence FFT incluse",
                [
                    ("Mini-tennis", "45 min × 30 semaines", "151"),
                    ("Enfants 7-12 ans", "1 h × 30 semaines", "191"),
                    ("Ados (intitulé à confirmer)", "1 h 30 × 30 semaines", "351"),
                ],
            ),
            (
                "Formules adultes",
                "Licence FFT incluse",
                [
                    ("Simple adhésion", "Accès libre aux courts", "106"),
                    ("École de tennis adultes", "Groupe de 4 · 1 h × 30 semaines", "321"),
                    ("École de tennis adultes", "Groupe de 4 · 1 h 30 × 30 semaines", "431"),
                ],
            ),
            (
                "À la carte",
                "Accès aux courts",
                [
                    ("Adhésion mensuelle", "Le 1er mois, puis 10 € par mois", "40"),
                    ("Carte d'été", "Pour 2 mois", "40"),
                ],
            ),
        ]
        for i, (name, note, items) in enumerate(prices):
            cat = PriceCategory.objects.create(name=name, note=note, order=i)
            for j, (label, detail, amount) in enumerate(items):
                cat.prices.create(label=label, detail=detail, amount=Decimal(amount), order=j)

    def _news(self) -> None:
        published = Article.Status.PUBLISHED
        articles = [
            (
                "Cours particuliers avec Stéphane",
                "Cours individuels ou à deux, tous niveaux et tous âges, toute l'année.",
                "Stéphane propose des cours particuliers, seul ou à deux, pour tous les niveaux et "
                "tous les âges, toute l'année selon ses disponibilités.\n\n"
                "Renseignements auprès du club.",
                aware(2026, 9, 20),
                published,
            ),
            (
                "Forum des associations",
                "Retrouvez-nous au forum : inscriptions, plannings et reprise des cours.",
                "Le club tiendra un stand au forum des associations le dimanche 6 septembre "
                "de 10h à 12h.\n\nLes plannings, presque finalisés, seront envoyés la semaine "
                "suivante. Reprise des cours la semaine du 14 septembre.",
                aware(2026, 9, 1),
                published,
            ),
            (
                "La boutique du club est ouverte",
                "Tenues bleu marine au logo du club, à commander en ligne.",
                "La boutique en ligne du club est opérationnelle : les articles sont bleu marine "
                "avec le logo du club en blanc.",
                aware(2026, 7, 10),
                published,
            ),
            (
                "Test tennis : venez découvrir le club",
                "Après-midi découverte ouverte à tous, débutants ou non, dès 4 ans.",
                "Découverte du club et test ouvert à tous, débutants ou non, à partir de 4 ans, "
                "le samedi 27 juin l'après-midi.",
                aware(2026, 6, 15),
                published,
            ),
            ("Octobre Rose", "", "", aware(2026, 10, 1), Article.Status.DRAFT),
            ("Assemblée générale", "", "", aware(2026, 11, 1), Article.Status.DRAFT),
            ("Les 40 ans du club", "", "", aware(2025, 6, 1), Article.Status.DRAFT),
        ]
        for title, summary, body, when, status in articles:
            Article.objects.create(title=title, summary=summary, body=body, published_at=when, status=status)

        events = [
            ("Octobre Rose", date(2026, 10, 31), "Animation caritative du club"),
            ("Animation parents/enfants et assemblée générale", date(2026, 11, 21), ""),
            ("Animation ados", date(2027, 3, 27), ""),
            ("Loto du tennis", date(2027, 4, 24), ""),
            ("Char du tennis", date(2027, 5, 17), "Fête de Pentecôte"),
            ("Fête du tennis", date(2027, 6, 12), ""),
        ]
        for title, when, description in events:
            Event.objects.create(title=title, start_date=when, description=description)

    def _teaching(self) -> None:
        Coach.objects.create(
            name="Stéphane Roszak",
            title="Diplômé d'État · 28 ans d'expérience",
            bio="Stéphane encadre l'école de tennis du club, du mini-tennis aux adultes, "
            "et propose des cours particuliers toute l'année.",
            offers_private_lessons=True,
        )
        # Le site actuel donne deux versions des horaires : version 1 reprise, à confirmer.
        slots = [
            ("Du lundi au vendredi", "à partir de 16h30", "Enfants, ados et adultes", ""),
            ("Mercredi", "de 11h30 à 20h", "Toutes catégories d'âge", ""),
            ("Vendredi", "à partir de 13h", "Enfants, ados et adultes", ""),
        ]
        for i, (days, hours, audience, note) in enumerate(slots):
            ScheduleItem.objects.create(days=days, hours=hours, audience=audience, note=note, order=i)

    def _competition(self) -> None:
        teams = [
            (
                "Hommes",
                Team.Category.MEN,
                [
                    ("Caisse d'Épargne (Hommes 1 et 2)", "2025/2026", "3e de poule", False),
                    ("Challenge Laffont", "", "2e de poule", False),
                    ("GAN", "", "2e de poule", False),
                    ("Challenge Hermet", "", "5e de poule", False),
                ],
            ),
            (
                "Femmes",
                Team.Category.WOMEN,
                [
                    ("Coupe Courtès", "2025", "Victoire", True),
                    ("Challenge Laffont", "", "Victoire du tournoi", True),
                    ("Caisse d'Épargne", "2025/2026", "2e de poule", False),
                    ("Challenge Hermet", "", "Quart de finale", False),
                    ("GAN", "", "Huitième de finale", False),
                ],
            ),
            ("Jeunes 11/12 ans", Team.Category.YOUTH, [("Caisse d'Épargne", "2025", "Défaite", False)]),
            ("Jeunes 13/14 ans", Team.Category.YOUTH, [("Caisse d'Épargne", "2025", "Défaite", False)]),
            ("Jeunes 15/16 ans", Team.Category.YOUTH, [("Caisse d'Épargne", "2025", "Défaite", False)]),
            ("Filles jeunes", Team.Category.YOUTH, []),
        ]
        for i, (name, category, results) in enumerate(teams):
            team = Team.objects.create(name=name, category=category, order=i)
            for j, (competition, season, result, is_win) in enumerate(results):
                team.results.create(competition=competition, season=season, result=result, is_win=is_win, order=j)

        x_clubs = Tournament.objects.create(
            name="Tournoi des X clubs",
            period="Octobre 2024 → avril 2025",
            description="Avec Auzielle-Lauzerville, Caraman, Préserville, La Cocagne (Lanta - "
            "St-Pierre-de-Lages), Ste-Foy-d'Aigrefeuille, Escalquens et Bourg-St-Bernard.",
            order=0,
        )
        for j, (category, winner, finalist) in enumerate(
            [
                ("Dames 4e série", "Justine", "Élise"),
                ("Dames 3e série", "", "Emmanuelle"),
                ("Hommes 3e série", "", "Aurélien"),
                ("Filles 15/18 ans", "", "Justine"),
            ]
        ):
            x_clubs.results.create(category=category, winner=winner, finalist=finalist, order=j)
        Tournament.objects.create(name="Tournoi interne", period="Novembre 2024 → juin 2025", order=1)
        for i, name in enumerate(
            ["Tournoi de Sorèze", "Tournoi de Castres", "Tournoi de Saint-Sulpice-la-Pointe"], start=2
        ):
            Tournament.objects.create(name=name, order=i)

    def _demo_users(self) -> None:
        if not settings.DEBUG:
            raise CommandError("--demo-users est réservé au développement (DJANGO_DEBUG=true).")
        sync_moderators_group()
        moderators = Group.objects.get(name=MODERATORS_GROUP)
        for username, superuser in [("admin", True), ("moderateur", False)]:
            password = secrets.token_urlsafe(9)
            user, _ = User.objects.get_or_create(username=username)
            user.is_staff = True
            user.is_superuser = superuser
            user.set_password(password)
            user.save()
            if not superuser:
                user.groups.add(moderators)
            self.stdout.write(f"  {username:<11} / {password}")
