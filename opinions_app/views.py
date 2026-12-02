"""View-функции приложения."""

import random

from flask import Blueprint, abort, redirect, render_template, request, url_for

from . import db
from .forms import OpinionForm
from .models import Opinion

bp = Blueprint('opinions', __name__)


@bp.route('/')
def index():
    """Главная страница: последние мнения о фильмах."""
    opinions = Opinion.query.order_by(Opinion.timestamp.desc()).all()
    return render_template('index.html', opinions=opinions[:10])


@bp.route('/opinions/<int:index>')
def opinion_view(index):
    """Страница отдельного мнения."""
    opinions = Opinion.query.order_by(Opinion.timestamp.desc()).all()
    try:
        opinion = opinions[index]
    except IndexError:
        abort(404)
    return render_template(
        'opinion.html',
        opinion=opinion,
        index=index,
        total=len(opinions),
    )


@bp.route('/opinions/random')
def random_opinion():
    """Перебрасывает пользователя на случайное мнение."""
    last_index = Opinion.query.count() - 1
    if last_index < 0:
        # В базе пока нет ни одного мнения — показываем главную страницу.
        return redirect(url_for('opinions.index'))
    index = random.randint(0, last_index)
    return redirect(url_for('opinions.opinion_view', index=index))


@bp.route('/add', methods=['GET', 'POST'])
def add_opinion():
    """Добавление нового мнения о фильме."""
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
        return redirect(url_for('opinions.index'))
    return render_template('add_opinion.html', form=form)
