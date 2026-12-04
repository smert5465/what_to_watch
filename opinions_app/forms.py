"""Классы форм приложения."""

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField, URLField
from wtforms.validators import DataRequired, Optional, URL


class OpinionForm(FlaskForm):
    """Форма добавления нового мнения о фильме."""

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
