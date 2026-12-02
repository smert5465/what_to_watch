# what_to_watch/settings.py

import os

from dotenv import load_dotenv

# Читаем переменные окружения из файла .env, который лежит рядом с этим файлом.
load_dotenv()


class Config(object):
    """Настройки приложения.

    Значения берутся из переменных окружения (.env), чтобы секретные данные
    не хранились в коде и не попадали в репозиторий.
    """

    SQLALCHEMY_DATABASE_URI = os.getenv(
        'SQLALCHEMY_DATABASE_URI', 'sqlite:///db.sqlite3'
    )
    SECRET_KEY = os.getenv('SECRET_KEY', 'MY_SECRET_KEY')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
