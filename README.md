# Что посмотреть

Учебный проект на Flask: сайт, где зрители делятся мнениями о фильмах.
Код разложен по модулям пакета `opinions_app`, настройки вынесены
в `settings.py`, а секреты — в `.env`.

## Структура проекта

```
what_to_watch/
├── instance/
│   └── db.sqlite3          # файл базы данных SQLite
├── migrations/             # миграции Alembic (flask db ...)
├── opinions_app/           # пакет приложения
│   ├── static/             # статика (css)
│   ├── templates/          # шаблоны Jinja2
│   ├── __init__.py         # конструктор пакета: app, db, migrate
│   ├── cli_commands.py     # команда load_opinions
│   ├── error_handlers.py   # обработчики ошибок 404 и 500
│   ├── forms.py            # формы WTForms
│   ├── models.py           # модель Opinion
│   └── views.py            # view-функции
├── backup/
│   └── opinions_app.py     # резервная копия исходного монолитного файла
├── opinions_app.py         # старая точка входа (заменена пакетом)
├── .env                    # переменные окружения (не попадает в git)
├── .flaskenv               # FLASK_APP для команды flask
├── .gitignore
├── conftest.py             # корень проекта в sys.path для тестов
├── opinions.csv            # данные для загрузки мнений
├── README.md
├── requirements.txt
└── settings.py             # класс Config
```

## Запуск

```bash
python -m venv .venv
.venv/Scripts/activate        # Windows
# source .venv/bin/activate   # Linux / macOS

pip install -r requirements.txt

flask db upgrade             # применить миграции
flask load_opinions          # загрузить мнения из opinions.csv
flask run
```

Приложение будет доступно по адресу <http://127.0.0.1:5000/>.

## Маршруты

| Маршрут | Назначение |
| --- | --- |
| `/` | последние 10 мнений |
| `/opinions/<index>` | страница отдельного мнения |
| `/add` | форма добавления мнения |

## Как связаны модули

`opinions_app/__init__.py` создаёт `app` (Flask), `db` (SQLAlchemy) и `migrate`
(Flask-Migrate), подключает настройки из `settings.py`. Модули пакета
импортируются **в конце** этого файла: они используют уже созданные `app` и `db`,
а импорт наверху дал бы циклическую зависимость.

- `models.py` — модель `Opinion` (`db.Model`);
- `forms.py` — `OpinionForm` на Flask-WTF;
- `views.py` — `index`, `opinion_view`, `add_opinion` (`@app.route`);
- `error_handlers.py` — `page_not_found` (404) и `internal_error` (500);
- `cli_commands.py` — команда `flask load_opinions`, читает `opinions.csv`.

## Настройки

`settings.py` читает переменные окружения из `.env`:

- `FLASK_APP` — указывает на пакет `opinions_app`;
- `SQLALCHEMY_DATABASE_URI` — адрес базы данных;
- `SECRET_KEY` — секретный ключ приложения.

В коде секретов нет, файл `.env` добавлен в `.gitignore`. Если `.env` нет,
`Config` использует безопасные значения по умолчанию, поэтому приложение
всё равно запускается.
