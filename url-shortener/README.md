# URL Shortener

## Описание
Инструмент сокращения ссылок. Позволяет сокращать ссылки, делать редирект по короткому коду и считать клики.

## Технологии
FastAPI, SQLAlchemy, PostgreSQL, Alembic, pytest. Написан на Python.

## Как запустить
1. Установите зависимости: `pip install -r requirements.txt`
2. Примените миграции: `alembic upgrade head`
3. Запустите сервер: `uvicorn main:app --reload`

## Примеры запросов
- Создать ссылку: `POST /links` с JSON `{"original_url": "https://..."}`
- Перейти по ссылке: `GET /{short_url}`
- Статистика: `GET /links/{short_url}/stats`
- Swagger: `http://127.0.0.1:8000/docs`