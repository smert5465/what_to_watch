# Что посмотреть

Учебный проект на Flask: сайт, где зрители делятся мнениями о фильмах.
Приложение собрано из модулей пакета `opinions_app`, настройки вынесены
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
│   └── views.py            # view-функции (Blueprint)
├── backup/
│   └── opinions_app.py     # резервная копия исходного монолитного файла
├── .env                    # переменные окружения (не попадает в git)
├── .gitignore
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
| `/opinions/random` | переход на случайное мнение |
| `/add` | форма добавления мнения |

## Настройки

`settings.py` читает переменные окружения из `.env`:

- `FLASK_APP` — указывает на пакет `opinions_app`;
- `SQLALCHEMY_DATABASE_URI` — адрес базы данных;
- `SECRET_KEY` — секретный ключ приложения.

В коде секретов нет, файл `.env` добавлен в `.gitignore`.
