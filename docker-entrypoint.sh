#!/bin/sh
set -e
# схема БД обновляется до старта API, иначе первый запрос упадёт на пустой базе
alembic upgrade head
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers
