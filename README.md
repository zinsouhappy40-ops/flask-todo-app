📝 Todo List Flask

Une application de gestion de tâches développée avec Flask.
Elle permet de créer, consulter, modifier et supprimer des tâches avec une architecture Flask structurée.

🚀 Fonctionnalités

- ✅ Création de tâches
- ✅ Affichage des tâches
- ✅ Modification des tâches
- ✅ Suppression des tâches
- ✅ Gestion des formulaires avec Flask-WTF
- 🔄 Authentification utilisateur (en cours)
- 🔄 Association des tâches aux utilisateurs (en cours)

🛠️ Technologies utilisées

Backend

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate (Alembic)
- Flask-WTF
- Flask-Bcrypt
- python-dotenv

Frontend

- HTML
- Tailwind CSS

Base de données

- SQLite

📂 Structure du projet

todo-app/
│
├── app/
│   ├── routes/
│   ├── models/
│   └── forms/
│
├── migrations/
├── templates/
├── static/
├── config.py
├── requirements.txt
├── package.json
└── README.md

⚙️ Installation

1. Cloner le projet

git clone <url-du-repo>
cd todo-app

2. Créer un environnement virtuel

python -m venv .venv

Activer l'environnement :

Windows :

.venv\Scripts\activate

Linux/macOS :

source .venv/bin/activate

3. Installer les dépendances Python

pip install -r requirements.txt

4. Configurer les variables d'environnement

Créer un fichier ".env" à la racine :

SECRET_KEY=votre_secret_key

5. Initialiser la base de données

flask db upgrade

6. Lancer l'application

flask run

L'application sera disponible sur :

http://127.0.0.1:5000

📌 Améliorations prévues

- Authentification complète
- Gestion des tâches par utilisateur
- Recherche et filtres
- Dashboard avec statistiques
- Déploiement en production

👤 Auteur

Projet personnel réalisé pour pratiquer le développement backend avec Flask.