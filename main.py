# import de flask, le moteur de l'appli
from flask import Flask
from auth.route import auth_bp
from tasks.route import task_bp
from user.route import user_bp
from extensions import db, migrate, csrf, talisman, login_manager, limiter, bcrypt
from config import Config
from models import User




def create_app():
    # on initialise app, propulsé par Flask, 
    #tout le socle du fonctionnement repose sur lui, les extensions 
    #sont connectés et appelé ailleurs
    app = Flask(__name__)
    app.config.from_object(Config)
    

    login_manager.init_app(app)
    login_manager.login_view == "authentification.index"
    # on connecte les extensions dont nous avons besoin à l'app
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    #talisman.init_app(app)
    #login_manager.init_app(app)
    #limiter.init_app(app)
    bcrypt.init_app(app)
    
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # on connecte les blueprints à l'app
    app.register_blueprint(auth_bp) 
    app.register_blueprint(task_bp)
    app.register_blueprint(user_bp)

    return app



if __name__ == "__main__":
    app = create_app()
    app.run(debug=True) #lancement de Flask avec
#détection des bugs en temps réel, pour les corriger
