"""View-функции приложения."""

from flask import abort, redirect, render_template, request, url_for

from . import app, db
from .forms import OpinionForm
from .models import Opinion


@app.route('/')
def index_view():
    """Главная страница: последние мнения о фильмах."""
    opinions = Opinion.query.order_by(Opinion.timestamp.desc()).all()
    return render_template('index.html', opinions=opinions[:10])


# Совместимость со старым именем функции (эндпоинт — index_view).
index = index_view


@app.route('/opinions/<int:index>')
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


@app.route('/add', methods=['GET', 'POST'])
def add_opinion_view():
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
        return redirect(url_for('index_view'))
    return render_template('add_opinion.html', form=form)
