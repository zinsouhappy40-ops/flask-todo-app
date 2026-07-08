from flask import Blueprint,render_template, redirect, url_for, request
from extensions import db
from flask_login import login_required
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired
from models import Task


class TaskForm(FlaskForm):
    title = StringField("Titre", validators=[DataRequired()])
    description = TextAreaField("Description", validators=[DataRequired()])


task_bp = Blueprint('tache', __name__, template_folder="templates")

@task_bp.route("/create", methods = ["GET", "POST"])
@login_required
def create_tasks():
    form = TaskForm()

    if request.method == "POST":
        if form.validate_on_submit():
            task = Task(title=form.title.data, description=form.description.data)

            db.session.add(task)
            db.session.commit()
            return redirect(url_for("tache.list_tasks"))
    return render_template("create.html", form=form)

@task_bp.route("/lists_tasks", methods=["GET"])
@login_required
def list_tasks():
    tasks = Task.query.all()
    
    total_tasks = Task.query.count()

    completed_tasks = Task.query.filter_by(completed=True).count()

    pending_tasks = Task.query.filter_by(completed=False).count()

    return render_template("list.html", tasks=tasks, total_tasks=total_tasks, completed_tasks=completed_tasks, pending_tasks=pending_tasks)

@task_bp.route("/edit/<int:id>", methods = ["GET", "POST"])
@login_required
def edit_tasks(id):
    task = Task.query.get_or_404(id)
    form = TaskForm()
    if request.method == "GET":
        
        return render_template("edit.html", task=task)
    else:
        task = Task.query.get_or_404(id)
        task.title = form.title.data
        task.description = form.description.data

        db.session.commit()

        return redirect(url_for("tache.list_tasks"))

@task_bp.route("/delete/<int:id>")
def delete_task(id):
    task = Task.query.get_or_404(id)

    db.session.delete(task)
    db.session.commit()

    return redirect(url_for("tache.list_tasks"))

@task_bp.route("/terminer/<int:id>")
def completed_task(id):
    task = Task.query.get_or_404(id)

    task.completed = True
    db.session.commit()

    return redirect(url_for("tache.list_tasks"))