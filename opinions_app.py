
"""Исходный (монолитный) файл проекта — старая точка входа.

Код приложения распределён по модулям пакета opinions_app, поэтому в работе
приложения этот файл не участвует: при `import opinions_app` Python выбирает
пакет (каталог opinions_app/), а не этот модуль. Файл оставлен как копия
исходного кода (дубликат лежит в backup/opinions_app.py) и приведён к PEP8.
"""

from csv import DictReader

from flask import Flask, abort, redirect, render_template, request, url_for
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField, URLField
from wtforms.validators import DataRequired, Optional, URL


class Config(object):
    SQLALCHEMY_DATABASE_URI = 'sqlite:///db.sqlite3'
    SECRET_KEY = 'MY_SECRET_KEY'


app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)


class Opinion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    text = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(100))
    timestamp = db.Column(db.DateTime, index=True)
    added_by = db.Column(db.String(64))


class OpinionForm(FlaskForm):
    title = StringField(
        'Название фильма',
        validators=[
            DataRequired(message='Обязательное поле — заполните его.')
        ],
    )
    text = TextAreaField(
        'Мнение о фильме',
        validators=[
            DataRequired(message='Обязательное поле — заполните его.')
        ],
    )
    source = URLField('Ссылка на источник', validators=[Optional(), URL()])
    submit = SubmitField('Добавить')


@app.route('/')
def index():
    opinions = Opinion.query.order_by(Opinion.timestamp.desc()).all()
    return render_template('index.html', opinions=opinions[:10])


@app.route('/opinions/<int:index>')
def opinion_view(index):
    opinions = Opinion.query.order_by(Opinion.timestamp.desc()).all()
    try:
        opinion = opinions[index]
    except IndexError:
        abort(404)
    return render_template('opinion.html', opinion=opinion, index=index)


@app.route('/add', methods=['GET', 'POST'])
def add_opinion():
    form = OpinionForm()
    if form.validate_on_submit():
        opinion = Opinion(
            title=form.title.data,
            text=form.text.data,
            source=form.source.data or None,
            added_by=request.remote_addr,
        )
        db.session.add(opinion)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_opinion.html', form=form)


@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500


@app.cli.command('load_opinions')
def load_opinions_command():
    """Загружает мнения о фильмах из opinions.csv в базу данных."""
    with open('opinions.csv', encoding='utf-8') as csv_file:
        reader = DictReader(csv_file)
        counter = 0
        for row in reader:
            opinion = Opinion(
                title=row['title'],
                text=row['text'],
                source=row['source'] or None,
                added_by=row['added_by'] or None,
            )
            db.session.add(opinion)
            counter += 1
        db.session.commit()
    print(f'Загружено мнений: {counter}')

