# Estate — Module Odoo 18

> Module de gestion immobilière complet intégré nativement à Odoo 18.

---

## 📋 Table des matières

- [Présentation](#présentation)
- [Fonctionnalités](#fonctionnalités)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Structure du module](#structure-du-module)
- [Modèles de données](#modèles-de-données)
- [Workflows](#workflows)
- [Restrictions et logique métier](#restrictions-et-logique-métier)
- [Vues disponibles](#vues-disponibles)
- [Rapports PDF](#rapports-pdf)
- [Données de démonstration](#données-de-démonstration)
- [Dépendances](#dépendances)

---

## 📖 Présentation

**Estate** est un module Odoo 18 de gestion immobilière complète. Il permet de gérer le cycle de vie entier d'un bien immobilier : mise en vente, réception et traitement des offres, location, suivi des interventions techniques, inventaire des pièces, et génération automatique de factures lors des ventes.

Le module s'intègre nativement avec les modules Odoo existants :
- `base` — fonctionnalités fondamentales Odoo
- `account` — facturation automatique à la vente
- `mail` — chatter et suivi des enregistrements
- `contacts` — gestion des acheteurs et locataires via `res.partner`

---

## ✨ Fonctionnalités

### Gestion des propriétés

| Fonctionnalité | Description |
|----------------|-------------|
| **Fiche propriété** | Enregistrement complet avec surface, chambres, jardin, garage, localisation |
| **Champs calculés** | Surface totale (habitable + jardin), meilleure offre, nombre d'offres |
| **Double statut** | Statut de vente (`state`) indépendant de la disponibilité locative (`availability_state`) |
| **Tags colorés** | Étiquettes Many2many avec couleurs personnalisables |
| **Stat button** | Compteur d'offres cliquable ouvrant directement la liste filtrée |
| **Onchange jardin** | Pré-remplissage automatique de la surface et l'orientation si jardin coché |

### Gestion des offres d'achat

| Fonctionnalité | Description |
|----------------|-------------|
| **Offres multiples** | Plusieurs acheteurs peuvent faire des offres sur une même propriété |
| **Validité** | Durée de validité en jours avec calcul automatique de la date limite |
| **Acceptation/Refus** | Accepter une offre refuse automatiquement toutes les autres |
| **Mise à jour automatique** | Le prix de vente et l'acheteur sont mis à jour lors de l'acceptation |

### Gestion des locations

| Fonctionnalité | Description |
|----------------|-------------|
| **Workflow location** | Brouillon → Validée → En cours → Terminée avec transitions contrôlées |
| **Durée calculée** | Nombre de jours calculé automatiquement depuis les dates début/fin |
| **Disponibilité** | Mise à jour automatique de `availability_state` (Libre/Réservée/Occupée) |
| **États des lieux** | Champ texte pour documenter l'état de la propriété |
| **Calendrier** | Vue calendrier des locations avec plage date début/fin |
| **Graphique** | Vue graphique (barres) loyer par propriété |
| **Anti-chevauchement** | Blocage des locations qui se chevauchent sur la même propriété |

### Gestion des interventions

| Fonctionnalité | Description |
|----------------|-------------|
| **Types** | Maintenance, Réparation, Inspection, Rénovation, Autre |
| **Workflow strict** | Planifiée → En cours → Terminée (impossible de sauter une étape) |
| **Historique** | Toutes les interventions consultables par propriété |

### Gestion des pièces

| Fonctionnalité | Description |
|----------------|-------------|
| **Inventaire des pièces** | Chaque propriété peut avoir plusieurs pièces avec superficie |
| **Types de pièces** | Référentiel de types (Chambre, Cuisine, Salon...) avec contrainte d'unicité |
| **Cascade** | Suppression automatique des pièces si la propriété est supprimée |

### Locataires

| Fonctionnalité | Description |
|----------------|-------------|
| **Réutilisation contacts** | Les locataires sont des `res.partner` existants (pas de nouveau modèle) |
| **Onglet Locations** | Onglet ajouté dans la fiche Contact listant toutes ses locations |
| **Menu dédié** | Vue filtrée sur les contacts ayant au moins une location |

### Intégration comptabilité

| Fonctionnalité | Description |
|----------------|-------------|
| **Facture automatique** | Création d'une facture `account.move` lors du passage à l'état "Vendu" |
| **Deux lignes** | Ligne prix de vente + ligne frais administratifs (6%) |
| **Lien direct** | Bouton stat dans la fiche propriété pour accéder à la facture |

---

## ⚙️ Prérequis

- **Odoo 18.0** installé et fonctionnel
- **Python 3.11+**
- **PostgreSQL 14+**
- **wkhtmltopdf** installé sur le système (pour les rapports PDF)
- Le module Odoo **Comptabilité (account)** installé

### Vérifier wkhtmltopdf

```bash
wkhtmltopdf --version
# Résultat attendu : wkhtmltopdf 0.12.6 (with patched qt)
```

Si non installé, télécharger sur [https://wkhtmltopdf.org/downloads.html](https://wkhtmltopdf.org/downloads.html)

---

## 🚀 Installation

### Étape 1 — Copier le module

Copier le dossier `estate` dans le dossier `addons` d'Odoo :

```
C:\Users\LENOVO\Downloads\odoo-18.0\odoo-18.0\addons\estate\
```

### Étape 2 — Vérifier `odoo.conf`

```ini
[options]
addons_path = C:\Users\LENOVO\Downloads\odoo-18.0\odoo-18.0\addons
wkhtmltopdf_path = C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe
```

### Étape 3 — Installer le module Comptabilité (si pas déjà fait)

Dans Odoo → Apps → rechercher **"Accounting"** → Installer

### Étape 4 — Installer Estate

#### Via la ligne de commande (recommandé)

```bash
cd C:\Users\LENOVO\Downloads\odoo-18.0\odoo-18.0

python odoo-bin -i estate -d NOM_DE_LA_BASE -c odoo.conf
```

> Remplacer `NOM_DE_LA_BASE` par le nom de votre base de données Odoo.

#### Via l'interface Odoo

1. Activer le **mode développeur** : Paramètres → Activer le mode développeur
2. Aller dans **Apps → Mettre à jour la liste des apps**
3. Rechercher **"Real Estate"**
4. Cliquer sur **Installer**

### Étape 5 — Vérifier l'installation

Le menu **Immobilier** doit apparaître dans la barre de navigation avec 6 sous-menus :
- Propriétés
- Locations
- Locataires
- Interventions
- Pièces
- Types de pièces

---

## 📁 Structure du module

```
estate/
│
├── __init__.py                          # Point d'entrée Python
├── __manifest__.py                      # Métadonnées et dépendances
│
├── models/
│   ├── __init__.py                      # Import de tous les modèles
│   ├── estate_property.py               # Modèle principal estate.property
│   ├── estate_property_offer.py         # Modèle estate.property.offer
│   ├── estate_property_tag.py           # Modèle estate.property.tag
│   ├── estate_property_inherited.py     # Héritage res.users + res.partner
│   ├── estate_rental.py                 # Modèle estate.rental (locations)
│   ├── estate_intervention.py           # Modèle estate.intervention
│   ├── estate_room.py                   # Modèle estate.room (pièces)
│   └── estate_room_type.py              # Modèle estate.room.type
│
├── views/
│   ├── estate_property_views.xml        # Vues propriétés + tous les menus
│   ├── estate_property_inherited_views.xml  # Héritage vues Contact et Utilisateur
│   ├── estate_property_report.xml       # Rapport PDF QWeb fiche propriété
│   ├── estate_rental_views.xml          # Vues locations (liste, form, kanban, calendrier, graphique)
│   ├── estate_intervention_views.xml    # Vues interventions
│   ├── estate_room_views.xml            # Vues pièces
│   └── estate_room_type_views.xml       # Vues types de pièces
│
├── security/
│   └── ir.model.access.csv              # Droits d'accès CRUD pour tous les modèles
│
└── demo/
    └── demo.xml                         # Données de démonstration
```

---

## 🗃️ Modèles de données

### `estate.property` — Propriété immobilière

| Champ | Type | Description |
|-------|------|-------------|
| `name` | Char | Nom de la propriété (obligatoire) |
| `state` | Selection | État de vente : new / offer_received / offer_accepted / sold / cancelled |
| `availability_state` | Selection | Disponibilité locative : free / occupied / reserved |
| `expected_price` | Float | Prix attendu (obligatoire, > 0) |
| `selling_price` | Float | Prix de vente final (readonly, mis à jour automatiquement) |
| `bedrooms` | Integer | Nombre de chambres (défaut : 2) |
| `living_area` | Integer | Surface habitable en m² |
| `garden` | Boolean | Présence d'un jardin |
| `garden_area` | Integer | Surface du jardin en m² |
| `garden_orientation` | Selection | Orientation : Nord / Sud / Est / Ouest |
| `garage` | Boolean | Présence d'un garage |
| `total_area` | Integer | Surface totale calculée (living_area + garden_area) |
| `best_price` | Float | Meilleure offre reçue (calculée) |
| `offer_count` | Integer | Nombre d'offres reçues (calculé) |
| `user_id` | Many2one | Vendeur (res.users, défaut : utilisateur connecté) |
| `buyer_id` | Many2one | Acheteur (res.partner, mis à jour à l'acceptation d'offre) |
| `tag_ids` | Many2many | Tags colorés |
| `offer_ids` | One2many | Offres reçues |
| `room_ids` | One2many | Pièces de la propriété |

### `estate.property.offer` — Offre d'achat

| Champ | Type | Description |
|-------|------|-------------|
| `price` | Float | Prix proposé (> 0) |
| `status` | Selection | accepted / refused |
| `partner_id` | Many2one | Acheteur (res.partner) |
| `property_id` | Many2one | Propriété concernée |
| `validity` | Integer | Validité en jours (défaut : 7) |
| `date_deadline` | Date | Date limite calculée (create_date + validity), avec inverse |

### `estate.property.tag` — Tag / Étiquette

| Champ | Type | Description |
|-------|------|-------------|
| `name` | Char | Nom du tag (unique) |
| `color` | Integer | Couleur de l'étiquette (0-11) |

### `estate.rental` — Location

| Champ | Type | Description |
|-------|------|-------------|
| `partner_id` | Many2one | Locataire (res.partner) |
| `property_id` | Many2one | Propriété louée |
| `date_reservation` | Date | Date de réservation (défaut : aujourd'hui) |
| `date_start` | Date | Date de début (obligatoire) |
| `date_end` | Date | Date de fin (obligatoire) |
| `duration` | Integer | Durée en jours (calculée automatiquement) |
| `rent` | Float | Montant du loyer (> 0) |
| `payment_frequency` | Selection | Mensuelle / Trimestrielle / Annuelle |
| `inventory` | Text | États des lieux |
| `state` | Selection | draft / validated / ongoing / cancelled |

### `estate.intervention` — Intervention technique

| Champ | Type | Description |
|-------|------|-------------|
| `name` | Char | Référence de l'intervention |
| `date` | Date | Date de l'intervention |
| `intervention_type` | Selection | maintenance / repair / inspection / renovation / other |
| `property_id` | Many2one | Propriété concernée |
| `description` | Text | Description détaillée |
| `state` | Selection | planned / ongoing / done |

### `estate.room` — Pièce

| Champ | Type | Description |
|-------|------|-------------|
| `name` | Char | Nom de la pièce |
| `room_type_id` | Many2one | Type de pièce |
| `property_id` | Many2one | Propriété (cascade à la suppression) |
| `area` | Float | Superficie en m² |

### `estate.room.type` — Type de pièce

| Champ | Type | Description |
|-------|------|-------------|
| `name` | Char | Libellé du type (unique) |
| `description` | Text | Description |
| `room_ids` | One2many | Liste des pièces de ce type |

---

## 🔄 Workflows

### Workflow de vente — `estate.property`

```
new → offer_received → offer_accepted → sold
              ↘                ↘
           cancelled        cancelled
```

| Transition | Déclencheur | Action automatique |
|------------|-------------|-------------------|
| → `offer_received` | Réception d'une offre | Automatique |
| → `offer_accepted` | Acceptation d'une offre | Prix de vente + acheteur mis à jour, autres offres refusées |
| → `sold` | Bouton "Vendu" | Création automatique d'une facture client (prix + 6% frais) |
| → `cancelled` | Bouton "Annuler" | Bloqué si déjà vendu |

### Workflow de location — `estate.rental`

```
draft → validated → ongoing → (terminée = cancelled)
```

| Transition | Déclencheur | Effet sur `availability_state` |
|------------|-------------|-------------------------------|
| → `validated` | Bouton "Valider" | Propriété → **Réservée** |
| → `ongoing` | Bouton "Démarrer" | Propriété → **Occupée** |
| → terminée | Bouton "Terminer" | Propriété → **Libre** |
| → `cancelled` | Bouton "Annuler" | Propriété → **Libre** (bloqué si "En cours") |

### Workflow d'intervention — `estate.intervention`

```
planned → ongoing → done
```

> ⚠️ Le passage direct de `planned` à `done` est **interdit**.

---

## 🛡️ Restrictions et logique métier

### Sur `estate.property`

| Restriction | Type | Règle |
|-------------|------|-------|
| Prix attendu positif | SQL | `CHECK(expected_price > 0)` |
| Prix de vente positif | SQL | `CHECK(selling_price >= 0)` |
| Prix de vente ≥ 90% du prix attendu | Python `@api.constrains` | Bloque si `selling_price < 0.9 × expected_price` |
| Vente bloquée si annulée | Python `UserError` | Dans `action_sold()` |
| Annulation bloquée si vendue | Python `UserError` | Dans `action_cancel()` |

### Sur `estate.property.offer`

| Restriction | Type | Règle |
|-------------|------|-------|
| Prix d'offre positif | SQL | `CHECK(price > 0)` |

### Sur `estate.property.tag`

| Restriction | Type | Règle |
|-------------|------|-------|
| Nom de tag unique | SQL | `UNIQUE(name)` |

### Sur `estate.room.type`

| Restriction | Type | Règle |
|-------------|------|-------|
| Libellé unique | SQL | `UNIQUE(name)` |

### Sur `estate.rental`

| Restriction | Type | Règle |
|-------------|------|-------|
| Loyer positif | SQL | `CHECK(rent > 0)` |
| Date de fin > date de début | Python `@api.constrains` | `date_end > date_start` |
| Pas de chevauchement de dates | Python `@api.constrains` | Vérifie les locations actives sur la même propriété |
| Impossible de louer un bien vendu | Python `@api.constrains` | Bloque si `state in ('sold', 'cancelled')` |
| Annulation bloquée si en cours | Python `UserError` | Dans `action_cancel()` |

---

## 🖥️ Vues disponibles

### Menu Immobilier → Propriétés

| Vue | Description |
|-----|-------------|
| **Liste** | Tableau avec couleurs : vert si offre acceptée, grisé si vendu |
| **Kanban** | Cartes groupées par état avec prix, meilleure offre et tags |
| **Formulaire** | Fiche complète avec stat button, onglets Description / Offres / Pièces |
| **Recherche** | Filtres Disponible / Libre, regroupements par code postal / état / disponibilité |

### Menu Immobilier → Locations

| Vue | Description |
|-----|-------------|
| **Liste** | Tableau avec couleurs : vert si en cours, bleu si validée, grisé si annulée |
| **Kanban** | Cartes groupées par statut |
| **Calendrier** | Planning mensuel avec date début/fin, coloré par propriété |
| **Graphique** | Barres : loyer par propriété |
| **Formulaire** | Fiche avec workflow complet et onglet États des lieux |

### Menu Immobilier → Interventions

| Vue | Description |
|-----|-------------|
| **Liste** | Tableau avec couleurs : vert si terminée, orange si en cours |
| **Formulaire** | Fiche avec workflow Planifiée → En cours → Terminée |

---

## 📄 Rapport PDF

Un rapport QWeb est disponible depuis la fiche propriété (bouton **Imprimer → Fiche Propriété**) :

### Fiche Propriété

Contenu du rapport :
- En-tête avec logo entreprise
- Nom et état de la propriété
- Tableau informations générales (surface, chambres, garage, jardin...)
- Tableau informations financières (prix attendu, meilleure offre, prix de vente, acheteur)
- Description (si renseignée)
- Tags sous forme de badges
- Tableau des offres reçues (acheteur, prix, date limite, statut coloré)

> **Prérequis** : `wkhtmltopdf` doit être installé sur le système.

---

## 🗂️ Données de démonstration

Le fichier `demo/demo.xml` fournit des données prêtes à l'emploi :

| Données | Quantité | Détail |
|---------|----------|--------|
| **Tags** | 4 | Cosy, Rénové, Bon emplacement, Garage |
| **Propriétés** | 3 | Maison avec jardin, Appartement moderne, Villa avec piscine |
| **Offres** | 2 | Sur l'appartement moderne (1 acceptée, 1 refusée) |

> Les données de démo sont chargées uniquement si la base de données a été créée avec l'option **"Données de démonstration"** activée.

Pour forcer le chargement :
```bash
python odoo-bin -u estate -d NOM_BASE --without-demo=False -c odoo.conf
```

---

## 📦 Dépendances

### Modules Odoo requis

```python
'depends': [
    'base',      # Module fondamental Odoo
    'account',   # Facturation automatique lors d'une vente
]
```

### Aucune dépendance Python externe requise

Le module utilise uniquement les bibliothèques natives d'Odoo.

---

## 👥 Droits d'accès

| Modèle | Lecture | Écriture | Création | Suppression |
|--------|---------|----------|----------|-------------|
| `estate.property` | ✅ | ✅ | ✅ | ✅ |
| `estate.property.offer` | ✅ | ✅ | ✅ | ✅ |
| `estate.property.tag` | ✅ | ✅ | ✅ | ✅ |
| `estate.room.type` | ✅ | ✅ | ✅ | ✅ |
| `estate.room` | ✅ | ✅ | ✅ | ✅ |
| `estate.rental` | ✅ | ✅ | ✅ | ✅ |
| `estate.intervention` | ✅ | ✅ | ✅ | ✅ |

Tous les accès sont accordés au groupe `base.group_user` (utilisateurs internes Odoo).

---

## 📝 Notes de développement

- Le champ `availability_state` est **séparé** de `state` : un bien peut être "offre acceptée" ET "libre" simultanément
- Les locataires utilisent `res.partner` existant (pas de nouveau modèle) pour l'interopérabilité avec la comptabilité
- `ondelete="cascade"` sur les pièces : suppression automatique si la propriété est supprimée
- La syntaxe `invisible=` (pas `states=`) est utilisée conformément à Odoo 17+
- L'action `estate_tenants_action` est définie dans `estate_property_views.xml` (avant les menus) pour garantir l'ordre de chargement XML

---

## Auteur
**Moussa Ben Youssouf TRAORE**
- *Module développé dans le cadre du tutoriel Odoo 18 Server Framework 101 — Mai 2026*


## Instructeurs 

- **M Sedrick KOUAGNI**
- **M Junior Modeste KOFFI**