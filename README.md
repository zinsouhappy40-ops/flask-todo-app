# 📝 Todo List Flask

Application de gestion de tâches développée avec **Flask**, **SQLAlchemy** et **Tailwind CSS**.

Le projet suit une architecture Flask structurée basée sur :
- l'**Application Factory Pattern**
- les **Blueprints Flask**
- une séparation claire des responsabilités
- la gestion des migrations avec **Flask-Migrate (Alembic)**

---

# 🚀 Fonctionnalités

## Gestion des tâches

- ✅ Création de tâches
- ✅ Affichage des tâches
- ✅ Modification des tâches
- ✅ Suppression des tâches
- ✅ Marquage des tâches comme terminées

## Authentification

- 🔄 Inscription utilisateur
- 🔄 Connexion / déconnexion
- 🔄 Association des tâches aux utilisateurs

## Sécurité

- 🔄 Validation avancée des mots de passe
- 🔄 Protection contre les abus (rate limiting)
- 🔄 Headers de sécurité HTTP

---

# 🛠️ Technologies utilisées

## Backend

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate (Alembic)
- Flask-WTF
- Flask-Bcrypt
- Flask-Login
- python-dotenv

## Frontend

- HTML5
- Tailwind CSS
- JavaScript

## Base de données

- SQLite (développement)
- SQLAlchemy ORM

## Outils

- Git
- npm
- VS Code

---

# 📂 Architecture du projet

```
TODO-LIST/

├── admin/                  # Blueprint Administration
├── auth/                   # Blueprint Authentification
├── tasks/                  # Blueprint Gestion des tâches
├── user/                   # Blueprint Gestion utilisateur

├── instance/               # Base SQLite locale et fichiers privés
├── migrations/             # Historique des migrations Alembic

├── static/                 # Fichiers statiques
│   ├── css/                # CSS généré par Tailwind
│   ├── js/                 # Scripts JavaScript
│   └── images/

├── templates/              # Templates HTML Jinja2

├── .env                    # Variables d'environnement secrètes
├── .gitignore              # Fichiers ignorés par Git

├── config.py               # Configuration globale
├── extensions.py           # Initialisation des extensions Flask
├── main.py                 # Point d'entrée Application Factory
├── models.py               # Modèles SQLAlchemy
├── secu.py                 # Utilitaires sécurité

├── package.json            # Dépendances npm / Tailwind CSS
├── requirements.txt        # Dépendances Python
└── tailwind.config.js      # Configuration Tailwind
```

---

# 🏗️ Architecture Flask

## Blueprints

L'application est organisée en modules indépendants :

### auth/

Gestion de l'authentification :
- inscription
- connexion
- déconnexion

### tasks/

Gestion des tâches :
- création
- modification
- suppression
- affichage

### user/

Gestion des utilisateurs :
- profil
- informations utilisateur

### admin/

Fonctionnalités administratives.

---

# 📌 Rôle des fichiers principaux

## main.py

Point d'entrée de l'application.

Contient la fonction :

```python
create_app()
```

qui initialise l'application Flask selon le pattern Application Factory.

---

## extensions.py

Centralise les extensions Flask afin d'éviter les imports circulaires.

Exemples :

- SQLAlchemy
- Flask-Migrate
- Flask-Login
- Flask-Bcrypt

---

## models.py

Contient les modèles de données.

Exemple :

```text
User
 |
 |
Task
```

Les modèles sont convertis en tables SQL grâce à SQLAlchemy ORM.

---

## config.py

Contient les configurations de l'application :

- DevelopmentConfig
- ProductionConfig
- TestingConfig

Les données sensibles ne sont pas stockées directement ici.

---

## .env

Contient les variables sensibles :

Exemple :

```
SECRET_KEY=votre_secret
```

⚠️ Ce fichier ne doit jamais être envoyé sur GitHub.

---

## secu.py

Contient les fonctions liées à la sécurité :

- validation
- décorateurs d'autorisation
- fonctions utilitaires

---

# 🎨 Tailwind CSS

Tailwind est utilisé pour la partie interface.

Les fichiers importants :

```
package.json
tailwind.config.js
static/css/output.css
```

Le fichier `tailwind.config.js` permet d'indiquer les chemins où Tailwind doit rechercher les classes utilisées.

---

# ⚙️ Installation

## 1. Cloner le projet

```bash
git clone <url-du-repo>

cd TODO-LIST
```

---

## 2. Créer un environnement virtuel

```bash
python -m venv .venv
```

Activation :

### Windows

```bash
.venv\Scripts\activate
```

### Linux/macOS

```bash
source .venv/bin/activate
```

---

## 3. Installer les dépendances Python

```bash
pip install -r requirements.txt
```

---

## 4. Installer les dépendances frontend

```bash
npm install
```

---

## 5. Configurer les variables d'environnement

Créer un fichier :

```
.env
```

Ajouter :

```
SECRET_KEY=votre_secret_key
```

---

## 6. Initialiser la base de données

```bash
flask db upgrade
```

---

## 7. Compiler Tailwind CSS

Mode développement :

```bash
npx tailwindcss -i ./src/input.css -o ./static/css/output.css --watch
```

---

## 8. Lancer Flask

```bash
flask run
```

---

# 🔄 Workflow pour ajouter une fonctionnalité

Exemple : ajouter des catégories de tâches.

1. Créer un nouveau Blueprint :

```
categories/
```

2. Ajouter le modèle SQLAlchemy dans :

```
models.py
```

3. Créer une migration :

```bash
flask db migrate -m "Add categories"
```

4. Appliquer la migration :

```bash
flask db upgrade
```

5. Enregistrer le Blueprint dans :

```
main.py
```

6. Ajouter les templates :

```
templates/categories/
```

---

# 🔐 Sécurité appliquée

- Variables sensibles protégées avec `.env`
- Mots de passe hashés avec Flask-Bcrypt
- Protection CSRF avec Flask-WTF
- Base de données protégée par ORM SQLAlchemy
- Séparation claire des responsabilités

---

# 📌 Améliorations prévues

- Authentification complète
- Relation User ↔ Task
- Dashboard statistiques
- Recherche et filtres
- Tests automatisés
- Déploiement production

---

# 👤 Auteur

Projet personnel réalisé afin de pratiquer :

- développement backend Flask
- architecture web moderne
- bases de données relationnelles
- sécurité applicative
