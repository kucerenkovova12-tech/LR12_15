# Лабораторная работа №12 — Разработка приложения с помощью ИИ

**Студент:** Кучеренко Владимир Александрович
**Группа:** 221331
**Вариант:** 15 — маркетплейс: продавцы, товары, позиции заказов

---

## Описание

REST API маркетплейса на FastAPI + SQLAlchemy 2.0. Продавец (`Seller`) — товары (`Product`) — позиции
заказов (`OrderItem`). Изменяющие запросы требуют заголовок `X-API-Key`. Схема БД — через Alembic,
в Docker приложение работает с PostgreSQL, локально — с SQLite.

## Задания

| № | Задание | Статус | Где |
|---|---|---|---|
| 1 | CRUD с валидацией Pydantic | ✅ | `app/routers/` |
| 2 | Тесты и покрытие | ✅ | `tests/` |
| 3 | Рефакторинг плохого кода | ✅ | `bad_code/`, `docs/ai_notes.md` |
| 4 | Docker + PostgreSQL, настройки через окружение | ✅ | `Dockerfile`, `docker-compose.yml`, `.env.example` |
| 5 | Объяснение бизнес-логики (комиссия маркетплейса) | ✅ | `app/services.py`, `docs/ai_notes.md` |
| 6 | Документация | ✅ | `README.md`, Swagger на `/docs` |
| 7 | Миграции: связи один-ко-многим, индексы | ✅ | `migrations/versions/0001_init.py` |
| 8 | Уязвимости и их исправление | ✅ | `app/auth.py`, `docs/ai_notes.md` |
| 9 | SQL-отчёт: топ-5 товаров за 30 дней | ✅ | `app/reports.sql` |
| 10 | Regex: артикул `XX-NNNNN` | ✅ | `regex_check.py` |

## API

| Метод | Путь | Ключ |
|---|---|---|
| GET | `/health` | — |
| GET / POST | `/sellers` | POST |
| GET / POST | `/products` (`limit`, `offset`) | POST |
| GET / PUT / DELETE | `/products/{id}` | PUT, DELETE |
| GET | `/products/{id}/commission?quantity=N` | — |
| GET / POST | `/products/{id}/order-items` | POST |
| GET | `/reports/top` | — |

## Структура

```
app/
  main.py            # create_app(), подключение роутеров
  routers/           # sellers.py, products.py, stats.py
  models.py          # SQLAlchemy-модели
  schemas.py         # Pydantic
  services.py        # расчёт комиссии
  auth.py            # проверка X-API-Key
  db.py, settings.py
migrations/          # Alembic
bad_code/            # задание 3: было / стало
docs/ai_notes.md     # задания 3, 5, 8, 9
```

## Запуск в Docker

```bash
git clone https://github.com/kucerenkovova12-tech/LR12_15.git
cd LR12_15
cp .env.example .env
docker compose up -d --build
```

API — http://localhost:8000/docs. При старте контейнера `docker-entrypoint.sh` применяет миграции,
потом запускает uvicorn.

```bash
curl -X POST localhost:8000/sellers -H "X-API-Key: dev-key" -H "Content-Type: application/json" -d '{"name":"Shop"}'
```

## Локально (SQLite)

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Тесты

```bash
pytest
python regex_check.py
```

Тесты идут на SQLite в памяти, подменяя зависимость `session_dep`.

**Результат:** 30 passed, покрытие пакета `app` — 99%.
