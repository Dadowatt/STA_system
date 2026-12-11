# STA — Système de Traçabilité d’Activité

**STA** est une application web développée avec Django permettant de centraliser, suivre et gérer les activités d'une équipe de développement : corrections de bugs, sprints, veille technologique et autres interventions.

## Démonstration en ligne

L'application est déployée sur PythonAnywhere.

[![Voir la démonstration](https://img.shields.io/badge/D%C3%A9mo-Voir%20l%27application-0d6efd?style=for-the-badge)](https://dadowatt.pythonanywhere.com)

**Lien :** https://dadowatt.pythonanywhere.com

Vous pouvez créer un compte pour découvrir l'application.

> Cette version est destinée à la démonstration. Veuillez utiliser uniquement des données fictives et des images non confidentielles.

## 1. Fonctionnalités

- Inscription, connexion et déconnexion des utilisateurs.
- Tableau de bord des activités.
- Création, consultation, modification et suppression des activités.
- Classification des activités par catégorie.
- Ajout d'images et de captures d'écran.
- Recherche et filtrage des activités.
- Gestion des permissions selon l'auteur de l'activité.
- Exportation de l'ensemble des activités au format Excel (.xlsx).
- Gestion des catégories depuis l'interface d'administration.
- Interface responsive.

## 2. Technologies utilisées

| Technologie | Rôle |
| --- | --- |
| Python | Langage de programmation |
| Django 6.0.5 | Framework backend |
| MySQL | Base de données en développement |
| SQLite | Base de données en production |
| HTML / CSS | Structure et présentation |
| Bootstrap 5 | Interface utilisateur responsive |
| Bootstrap Icons | Icônes |
| Pillow | Gestion des images |
| openpyxl | Exportation Excel |
| python-dotenv | Gestion des variables d'environnement |
| PythonAnywhere | Hébergement |

## 3. Installation en local

### Prérequis

- Python 3.12 ou 3.13
- MySQL
- Git
- pip

### Étape 1 — Cloner le projet

```bash
git clone https://github.com/Dadowatt/STA_system.git
cd STA_system
```

### Étape 2 — Créer un environnement virtuel

```bash
python -m venv venv
```

Activer l'environnement virtuel :

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Étape 3 — Installer les dépendances

```bash
pip install -r requirements.txt
```

### Étape 4 — Créer la base de données

```sql
CREATE DATABASE sta_system
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### Étape 5 — Configurer les variables d'environnement

Créer un fichier `.env` à la racine du projet à partir du fichier `.env.example`.

```env
DB_NAME=sta_system
DB_USER=votre_utilisateur_mysql
DB_PASSWORD=votre_mot_de_passe_mysql
DB_HOST=127.0.0.1
DB_PORT=3306

SECRET_KEY=votre_cle_secrete
DEBUG=True
ENVIRONMENT=development
```

Adapter les paramètres de connexion à votre configuration MySQL.

Générer une clé secrète Django :

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copier la clé générée dans la variable `SECRET_KEY`.

Ne jamais publier le fichier `.env` sur GitHub.

### Étape 6 — Appliquer les migrations

```bash
python manage.py migrate
```

### Étape 7 — Créer un superutilisateur

```bash
python manage.py createsuperuser
```

### Étape 8 — Démarrer le serveur

```bash
python manage.py runserver
```

L'application est accessible à l'adresse :

http://127.0.0.1:8000/

### Étape 9 — Créer les catégories

Accéder à l'interface d'administration :

http://127.0.0.1:8000/admin/

Se connecter avec le compte administrateur et ajouter les catégories dans la section **Categories** (Bug, Sprint, Veille, etc.).

## 4. Déploiement

L'application est hébergée sur PythonAnywhere avec SQLite comme base de données de production.

Les dépendances de production sont disponibles dans le fichier `requirements-prod.txt`.

## Développeuse

**Dado Watt**

Projet individuel réalisé dans le cadre de la formation Simplon Sénégal.