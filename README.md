# tcbsb-site

Nouveau site du **Tennis Club de Bourg-Saint-Bernard** (31570), qui remplacera le
site statique actuel (<https://bourgsaintbernard-tc.fr/>).

- **Site public** moderne, lisible sur mobile, accessible : accueil, le club (bureau,
  tarifs, partenaires), vie du club (actualités, agenda), enseignement, compétition,
  contact (formulaire), mentions légales.
- **Interface d'administration** (admin Django, thème [Unfold](https://unfoldadmin.com/))
  pour que des **modérateurs** bénévoles mettent à jour tout le contenu sans toucher au code.

L'audit du site actuel et les choix qui en découlent sont dans [docs/AUDIT.md](docs/AUDIT.md).
Le guide pour les modérateurs est dans [docs/MODERATEURS.md](docs/MODERATEURS.md).

## Démarrage rapide

Prérequis : Python 3.12, [uv](https://docs.astral.sh/uv/), `make`.

```bash
make demo   # dépendances, .env, base SQLite, contenu du site actuel, comptes de démo
make run    # http://127.0.0.1:8000  ·  admin : http://127.0.0.1:8000/admin/
```

`make demo` affiche les mots de passe des comptes `admin` (tous les droits) et
`moderateur` (droits du groupe Modérateurs). Ces comptes ne peuvent être créés qu'en
développement (`DJANGO_DEBUG=true`).

`make help` liste toutes les commandes (`test`, `lint`, `fmt`, `ci`, `up`…).

## Stack

| Élément | Choix |
|---|---|
| Framework | Django 5.2 LTS (support jusqu'en avril 2028) |
| Administration | Admin Django + Unfold (onglets, glisser-déposer, actions, badges) |
| Base de données | SQLite en développement, PostgreSQL en production (`DATABASE_URL`) |
| Fichiers statiques | WhiteNoise (compressés, versionnés) |
| Serveur | Gunicorn dans une image Docker non root |
| Outillage | uv (dépendances verrouillées dans `uv.lock`), ruff, pytest |

## Organisation du code

```
config/          réglages (variables d'environnement), URL, menu de l'admin (unfold.py)
apps/core/       infos du club (fiche unique), chiffres clés, documents, contact,
                 rôle Modérateurs (roles.py), accueil, mentions légales, sitemap
apps/club/       bureau, tarifs, partenaires
apps/news/       actualités (brouillon / publié / programmé) et agenda
apps/teaching/   enseignants et créneaux de cours
apps/competition/ équipes et résultats, tournois
templates/       gabarits du site public
static/          CSS, JS, images
tests/           tests pytest
```

## Rôles et droits

| Rôle | Comment | Droits |
|---|---|---|
| Administrateur | `make superuser` ou case « Statut super-utilisateur » | Tout, y compris les comptes |
| Modérateur | Case « Statut équipe » + groupe **Modérateurs** | Tout le contenu du site ; fiche du club en modification seule ; messages de contact (traiter, supprimer) ; **aucun** accès aux comptes |

Les droits du groupe Modérateurs sont recalculés à chaque `migrate`
([apps/core/roles.py](apps/core/roles.py)) : un nouveau modèle de contenu leur est
ouvert automatiquement.

## Configuration

Tout passe par des variables d'environnement, documentées dans
[.env.example](.env.example). En production (`DJANGO_DEBUG=false`), `DJANGO_SECRET_KEY`
et `DJANGO_ALLOWED_HOSTS` sont obligatoires, et les protections HTTPS (HSTS, cookies
sécurisés, redirection) sont actives.

## Production (Docker)

```bash
cp .env.example .env   # renseigner DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS, POSTGRES_PASSWORD…
make up                # PostgreSQL + Gunicorn, port 8000 sur 127.0.0.1
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py seed_content   # une seule fois, reprise du contenu
```

Le conteneur applique les migrations au démarrage. Le site doit être servi derrière
un reverse proxy HTTPS (Traefik, Caddy, nginx…) qui transmet `X-Forwarded-Proto`.
Les fichiers téléversés (photos, documents) sont dans le volume `media` ; Django les
sert lui-même (`DJANGO_SERVE_MEDIA=true`), ce qui suffit pour le trafic d'un club.
À sauvegarder : le volume `db-data` (ou un `pg_dump`) et le volume `media`.

## Branches et versions

| Branche | Rôle |
|---|---|
| `main` | Production. Uniquement des fusions de `develop` (versions taguées `vX.Y.Z`). |
| `develop` | Intégration. Branche par défaut, cible de toutes les PR. |
| `feature/*`, `fix/*` | Travail en cours, créées depuis `develop`, fusionnées par PR. |

Chaque PR passe la CI ([.github/workflows/ci.yml](.github/workflows/ci.yml)) : ruff,
migrations à jour, `check --deploy`, tests sur PostgreSQL, construction de l'image.
Dependabot propose les mises à jour sur `develop` chaque semaine.
