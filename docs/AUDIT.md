# Audit du site actuel

Site analysé : <https://bourgsaintbernard-tc.fr/>, le 12 décembre 2026.

## Technique

- Site **statique** : 6 pages HTML écrites à la main (`index.html`, `mon_club.html`,
  `la_vie_du_club.html`, `enseignement.html`, `competition.html`, `contact.html`),
  servies par Apache.
- Bootstrap 5.3 chargé depuis un CDN, deux feuilles de style maison
  (`tronc_commun.css`, `index.css`), un script de surlignage du menu.
- **Aucun outil d'édition** : chaque mise à jour (une actualité, un tarif, un résultat)
  demande de modifier le HTML et de republier les fichiers. C'est la raison principale
  de la refonte.

## Contenu

| Page | Contenu |
|---|---|
| Accueil | Dernières actualités, coordonnées |
| Mon club | Présentation, chiffres, mot du président, bureau (7 membres), tarifs |
| La vie du club | Dates à retenir (saison 2026/2027), 7 actualités |
| Enseignement | Entraîneur, créneaux de l'école de tennis, calendrier (image) |
| Compétition | Résultats des équipes hommes, femmes, jeunes ; tournois |
| Contact | Adresse, téléphone du président, e-mail (pas de formulaire) |

Tout ce contenu est repris dans le nouveau site par la commande `seed_content`.

## Problèmes relevés

### Contenu contradictoire ou incomplet (à faire valider par le club)

| Problème | Choix retenu dans la reprise |
|---|---|
| « Mon club » donne **deux dates de création** (1985 et 1996) et deux jeux de chiffres (150 adhérents / 137 élèves vs 98 / 80) | 1985 (cohérent avec l'actualité « 40 ans du club ») et 150 / 137 (cohérent avec le mot du président sur la saison record) |
| « Enseignement » donne **deux versions des horaires** (16h30 ou 17h ; mercredi 11h30–20h ou jusqu'à 18h) | Première version reprise, **à confirmer** |
| Tarif jeunes à 351 € **sans intitulé** | Repris comme « Ados (intitulé à confirmer) » |
| Actualités « Assemblée générale », « Octobre Rose », « 40 ans du club » **sans texte** | Reprises en **brouillon** : à rédiger dans l'admin avant publication |
| Dates d'actualités **sans année** (« dimanche 6 septembre », « samedi 27 juin ») | Années déduites (2026) |
| Tournois de Sorèze, Castres, Saint-Sulpice-la-Pointe sans date ni résultat | Repris sans détail |

### Accessibilité

- Images sans texte alternatif (`alt` absent ou vide), y compris le logo.
- Menu et logo présents **deux fois** dans le code (version mobile et version bureau).
- Image de fond avec opacité appliquée à tout le `body` : contraste du texte réduit.
- Liens sans intitulé explicite (icônes réseaux sociaux).

### Ergonomie et référencement

- Pas de formulaire de contact, pas de carte.
- Pas de **mentions légales** (obligatoires pour un site édité par une association, LCEN).
- Pas de `sitemap.xml`, pas de description de page, titres identiques sur toutes les pages.
- Fautes de frappe (« Les planning », « Parlez en autour », fichier « Octrobre Rose.jpg »).

## Réponses apportées par le nouveau site

- **Admin pour les modérateurs** : tout le contenu ci-dessus est éditable dans
  l'admin, avec des droits limités (pas d'accès aux comptes). Actualités en brouillon,
  publiées ou programmées à une date future.
- **Une seule source par information** : les chiffres clés, horaires et tarifs sont
  saisis une fois et affichés partout où ils servent, ce qui supprime les doublons
  contradictoires.
- **Accessibilité** : HTML sémantique, lien d'évitement, menu mobile accessible
  (`aria-expanded`), texte alternatif demandé pour chaque image d'actualité, contrastes
  vérifiés, mouvements réduits respectés.
- **Contact** : formulaire avec consentement RGPD et anti-spam ; messages conservés dans
  l'admin, notification par e-mail optionnelle.
- **Référencement** : URL lisibles, titres et descriptions par page, `sitemap.xml`,
  `robots.txt`, **redirections 301** des anciennes adresses `.html`.
- **Mentions légales** éditables dans l'admin (hébergeur à compléter).

## À fournir par le club

1. Validation des points du tableau « contenu contradictoire ».
2. Logo en bonne définition (SVG ou PNG) et une photo pour l'accueil.
3. Photos du bureau, de l'entraîneur et des courts (avec l'accord des personnes).
4. Hébergeur retenu, pour les mentions légales.
5. Liste des modérateurs (nom, e-mail) pour créer leurs comptes.
