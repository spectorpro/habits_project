# Трекер полезных привычек (Django REST Framework)

## Стек
Python 3.14, Django, DRF, PostgreSQL, Redis, Celery, Docker, nginx, Poetry, GitHub Actions.

## Локальный запуск
1. Скопируйте `.env.template` в `.env` и заполните значения (SECRET_KEY, BOT_TOKEN).
2. `docker compose up --build` — поднимутся db, redis, app, celery, nginx.
3. Приложение доступно на `http://localhost` (nginx проксирует на gunicorn).

Запуск без Docker: создайте базу postgres, заполните `.env`
(POSTGRES_HOST=localhost) и выполните:
```
poetry install
python manage.py migrate
python manage.py runserver
```

## Переменные окружения
| Переменная | Назначение |
|---|---|
| SECRET_KEY | секретный ключ Django |
| DEBUG | режим отладки (False на сервере) |
| ALLOWED_HOSTS | хосты через запятую |
| POSTGRES_DB / POSTGRES_USER / POSTGRES_PASSWORD | параметры базы |
| POSTGRES_HOST / POSTGRES_PORT | адрес базы |
| REDIS_URL | адрес Redis-брокера |
| BOT_TOKEN | токен Telegram-бота |

## CI/CD
Workflow `.github/workflows/ci-cd.yml` запускается на пуш в develop и homework-ветки:
1. **tests** — линтер flake8 и тесты Django на PostgreSQL-сервисе;
2. **build** — проверка сборки Docker-образа;
3. **deploy** — только для пуша в develop: подключение по SSH к серверу,
   `git pull`, пересборка и перезапуск контейнеров.

## Деплой на сервер
1. Установите Docker и docker compose на сервер.
2. Клонируйте репозиторий в `/var/www/habits_project`, создайте там `.env`.
3. В GitHub → Settings → Secrets → Actions добавьте:
   `SSH_HOST`, `SSH_USER`, `SSH_KEY` (приватный ключ целиком).
4. Пуш в develop автоматически обновляет приложение на сервере.
