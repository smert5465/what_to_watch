"""Пользовательские команды Flask CLI."""

import csv
from datetime import datetime
from pathlib import Path

from . import app, db
from .models import Opinion

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / 'opinions.csv'
DATETIME_FORMAT = '%Y-%m-%d %H:%M:%S'


@app.cli.command('load_opinions')
def load_opinions_command():
    """Загружает мнения о фильмах из opinions.csv в базу данных."""
    if not CSV_PATH.exists():
        raise FileNotFoundError(f'Не найден файл с данными: {CSV_PATH}')

    with CSV_PATH.open(encoding='utf-8') as csv_file:
        reader = csv.DictReader(csv_file)
        counter = 0
        for row in reader:
            opinion = Opinion(
                title=row['title'],
                text=row['text'],
                source=row['source'] or None,
                added_by=row['added_by'] or None,
            )
            timestamp = row.get('timestamp')
            if timestamp:
                opinion.timestamp = datetime.strptime(
                    timestamp, DATETIME_FORMAT
                )
            db.session.add(opinion)
            counter += 1
        db.session.commit()
    print(f'Загружено мнений: {counter}')
