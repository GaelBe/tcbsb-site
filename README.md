# tcbsb-site

Nouveau site du **Tennis Club de Bourg-Saint-Bernard** (31570), qui remplacera le
site statique actuel (<https://bourgsaintbernard-tc.fr/>).

Objectifs :

- un site public moderne, lisible sur mobile, accessible ;
- une **interface d'administration** (admin Django) pour que des **modérateurs**
  bénévoles mettent à jour le contenu (actualités, agenda, tarifs, bureau,
  résultats…) sans toucher au code.

## Branches

| Branche | Rôle |
|---|---|
| `main` | Production. On n'y pousse jamais directement : uniquement des fusions de `develop` (versions). |
| `develop` | Intégration. Branche par défaut, cible de toutes les PR. |
| `feature/*`, `fix/*` | Travail en cours, créées depuis `develop`, fusionnées par PR. |
