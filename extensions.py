from flask_sqlalchemy import SQLAlchemy # c'est une ORM propre à flask qui gère l'ecriture des tables en ase de données
from flask_migrate import Migrate # permet de fait les modifs sans casser les tables
from flask_wtf import CSRFProtect # permet de securiser l'app contre le vol de sessions et le hijacking
from flask_talisman import Talisman # permet de forcer l'app a utilisé le https
from flask_login import LoginManager # permet de gérer de façon plus sécuriser l'authentification
from flask_limiter import Limiter # permet de limiter le nombre de tentatives
from flask_limiter.util import get_remote_address
from flask_bcrypt import Bcrypt






db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
talisman = Talisman()
login_manager = LoginManager()
limiter = Limiter(key_func=get_remote_address)
bcrypt = Bcrypt()