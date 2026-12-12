# tcbsb-site

Site du Tennis Club de Bourg-Saint-Bernard : Django (site public + admin Django
pour les modérateurs). Remplace le site statique <https://bourgsaintbernard-tc.fr/>.

## Règles

1. **Tout le contenu éditorial passe par l'admin.** Aucun texte du club codé en dur
   dans les gabarits (sauf libellés d'interface) : actualités, agenda, tarifs,
   bureau, résultats, coordonnées sont des modèles éditables par les modérateurs.
2. **Aucun secret dans Git.** Configuration par variables d'environnement
   (`.env`, ignoré par Git) ; `.env.example` reste complet et commenté.
3. **Langue** : interface, docs, messages de commit et `verbose_name` en français ;
   identifiants de code (modèles, champs, fonctions) en anglais.
4. **Branches** : `main` (production) ← `develop` (intégration, par défaut) ← `feature/*`.
   Jamais de push direct sur `main`.
5. **Nouveau modèle de contenu** : migration, admin (hériter de `apps.core.admin_base`),
   entrée dans le menu `config/unfold.py`, test dans `tests/test_admin.py::CONTENT_MODELS`.
   Les droits des modérateurs suivent automatiquement (`apps/core/roles.py`).

## Commandes

`make demo` (base de démo + comptes), `make run`, `make test`, `make lint`, `make fmt`,
`make ci` (avant chaque PR), `make up` (Docker : PostgreSQL + Gunicorn).
