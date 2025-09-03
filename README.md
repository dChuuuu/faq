alembic - папка с настройками миграций и самими миграциями
alembic.ini - конфиг настройки alembic
database.py - модуль инициализации асинхронных сессий в БД
example_env.py - переименовать в env.py и заполнить своими данными при запуске кода на Windows
main.py - главный исполняемый пакет
manager.py - бизнес-логика по работе с данными
models.py - описание SQLAlchemy моделей
schemas.py - типизация возвращения данных
serializers.py - типизация + валидация входных данных
tests.py - тесты

!!!ИНСТРУКЦИЯ ПО ЗАПУСКУ!!!

ДЛЯ LINUX
Сделать git clone https://github.com/dChuuuu/faq
Открыть alembic.ini и отредактировать sqlalchemy.url, указав креды пользователя, которому принадлежит проектная БД
В файле docker-compose.yml при необходимости изменить все environments
Открыть порт 8000 (ufw allow 8000/tcp для Ubuntu, firewall-cmd --add-port 8000/tcp для CentOS)
Находясь в рут-директории проекта, написать команду docker-compose up

ДЛЯ WINDOWS (не для прода)
Сделать git clone https://github.com/dChuuuu/faq
Переименовать example_env.py в env.py и заполнить его своими данными
Инициализировать виртуальное окружение командой python -m venv .venv
Активировать виртуальное окружение командой venv/scripts/activate
Установить все зависимости командой pip install -r requirements.txt
Создать БД и свою учётную запись через выполнение скрипта. Для этого, в корневой директории нужно написать команду python -m tools.database_creator
Открыть alembic.ini и отредактировать sqlalchemy.url, указав креды пользователя, которому принадлежит проектная БД
Запустить миграции командой alembic upgrade head
Запустить тестовую версию проекта командой fastapi run main.py(не для прода)