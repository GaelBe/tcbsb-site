# Journal des versions

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/),
numérotation [SemVer](https://semver.org/lang/fr/).

## [1.0.0] - 2026-12-12

Première version du nouveau site, en remplacement du site statique.

### Ajouté

- Site public : accueil, le club (présentation, mot du président, bureau, tarifs,
  partenaires), vie du club (actualités, agenda), enseignement, compétition, contact,
  mentions légales. Mobile d'abord, accessible.
- Interface d'administration (admin Django, thème Unfold) : tout le contenu est éditable ;
  actualités en brouillon, publiées ou programmées ; tri par glisser-déposer.
- Rôle « Modérateurs » : droits sur le contenu, aucun accès aux comptes.
- Formulaire de contact : consentement RGPD, anti-spam, messages dans l'admin,
  notification e-mail optionnelle.
- Référencement : sitemap.xml, robots.txt, redirections 301 des anciennes URL `.html`.
- Reprise du contenu du site actuel (`seed_content`).
- Docker (Gunicorn, PostgreSQL), CI GitHub Actions, Dependabot.

[1.0.0]: https://github.com/GaelBe/tcbsb-site/releases/tag/v1.0.0
