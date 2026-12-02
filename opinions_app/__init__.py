"""Конструктор пакета opinions_app.

Здесь создаются экземпляры приложения Flask и базы данных, подключаются
настройки и собираются в одно целое все модули пакета.
Именно этот пакет и выступает в роли приложения Flask.
"""

from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from settings import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Импорты модулей пакета специально расположены в конце файла:
# все они используют уже созданные объекты app и db.
# Поэтому эти импорты не поднимаются наверх — иначе получится циклический импорт.
from . import cli_commands, error_handlers, forms, models, views  # noqa: E402,F401

# Регистрируем blueprint с view-функциями.
app.register_blueprint(views.bp)
