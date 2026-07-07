from flask import Blueprint, redirect, url_for, render_template, request
from flask_login import current_user, login_user, logout_user
from models import User
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import Length, DataRequired, Email, ValidationError
from email_validator import validate_email, EmailNotValidError
from zxcvbn import zxcvbn
from extensions import bcrypt, db



class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(message="L'email est obligatoire"), Email(message="Format d'email invalide")])
    password = PasswordField("Password", validators=[DataRequired(message="Le mot de passe est obligatoire")])

    submit = SubmitField("Se connecter")

    def custom_email_validator(email):
        try:
            validated_email = validate_email(email)
            normalized_email = validated_email.email
            return normalized_email
        except EmailNotValidError:
            return "Email non valide"

auth_bp = Blueprint("auth", __name__, template_folder="templates")

@auth_bp.route("/")
def index():
    form = LoginForm()
    return render_template("login.html", form=form)

@auth_bp.route("/login", methods = ["GET","POST"])
def auth_login():
    form = LoginForm()
    if request.method == "POST":
        if form.validate_on_submit():
            email = form.email.data
            password = form.password.data
            
            user = User.query.filter_by(email = email).first()
            if user:
                if bcrypt.check_password_hash(user.password, password):
                    login_user(user)
                    if current_user.role != "admin":
                        return redirect(url_for("user.acceuil"))
                    return "Dashboard"
                message2 = "Mot de passe Incorrect"
                return render_template('login.html', message1=message2)
            message1 = "Utilisateur introuvable"
            return render_template('login.html', message1=message1, form=form)
        return render_template('login.html', form=form)
    return redirect(url_for('auth.index'))



class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(message="Le nom d'utilisateur est obligatoire"), Length(min=3, max=20, message="8 caractères minimum")])
    email = StringField("Email", validators=[DataRequired(message="L'email est obligatoire"), Email(message="Format d'email invalide")])
    password = PasswordField("Password", validators=[DataRequired(message="Le mot de passe est obligatoire")])

    def custom_email_validator(self, email):
        try:
            validated_email = validate_email(email)
            normalized_email = validated_email.email
            return normalized_email
        except EmailNotValidError:
            return "Email non valide"

    def validate_password(self, field):
        force_labels = {
            0:"Très faible",
            1:"Faible",
            2:"Moyen",
            3:"Fort",
            4:"Très fort",
            5:"Robuste"
        }

        password = field.data
        analyse = zxcvbn(password)

        score = analyse["score"]

        if score < 3:
            suggestion = analyse['feedback']['suggestions']
            aide = suggestion[0] if suggestion else "Choisissez une phrase secrète plus difficile à deviner."
            
            raise ValidationError(f"Mot de passe {force_labels[analyse['score']]}. Conseil : {aide}")

@auth_bp.route("/register", methods = ["GET","POST"])
def auth_register():
    form = RegisterForm()
    if request.method == "POST":
        if form.validate_on_submit():
            username = form.username.data
            email = form.email.data
            password = form.password.data
            
            user = User.query.filter_by(email = email).first()
            if user:
                message = "Cet email est déjà utilisé"
                return render_template('register.html', form=form, message=message)
            hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")
            new_user = User(username = username, email = email, password = hashed_password)
            db.session.add(new_user)
            db.session.commit()
            return redirect(url_for("auth.index"))
        return render_template('register.html', form=form)
    return render_template("register.html", form = form)



@auth_bp.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('auth.index'))