"""Модели приложения."""

from datetime import datetime, timezone

from . import db


def utcnow() -> datetime:
    """Текущее время в UTC без информации о часовом поясе."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Opinion(db.Model):
    """Мнение пользователя о фильме."""

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    text = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(100))
    timestamp = db.Column(db.DateTime, index=True, default=utcnow)
    added_by = db.Column(db.String(64))

    def to_dict(self) -> dict:
        """Превращает объект мнения в словарь."""
        return dict(
            id=self.id,
            title=self.title,
            text=self.text,
            source=self.source,
            timestamp=self.timestamp,
            added_by=self.added_by,
        )

    def from_dict(self, data: dict) -> None:
        """Заполняет поля объекта данными из словаря."""
        for field in ('title', 'text', 'source'):
            if field in data:
                setattr(self, field, data[field])

    def __repr__(self) -> str:
        return f'Opinion(title={self.title!r})'
