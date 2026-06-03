# Cloud Store

Веб-приложение для хранения файлов в облаке, построенное на Django. Пользователи могут создавать именованные хранилища (папки) и загружать в них файлы, которые хранятся в S3-совместимом объектном хранилище (MinIO).

---

## Стек технологий

| Слой | Технология |
|---|---|
| Backend | Python 3.14, Django 5.2 |
| База данных | PostgreSQL |
| Объектное хранилище | MinIO (S3-совместимый) |
| Библиотека для S3 | django-storages |
| Отладка | django-debug-toolbar |

---

## Структура проекта

```
repozitari/
├── config/                  # Конфигурация Django-проекта
│   ├── settings.py          # Настройки (БД, S3, приложения)
│   ├── urls.py              # Главный маршрутизатор URL
│   ├── wsgi.py              # WSGI-точка входа
│   └── asgi.py              # ASGI-точка входа
│
├── storage/                 # Приложение файлового хранилища
│   ├── models.py            # FileStorage, StorageItem
│   ├── views.py             # index, create_storage, storage_detail, delete_file
│   ├── forms.py             # StorageForm
│   ├── urls.py              # Маршруты хранилища
│   ├── admin.py             # Регистрация моделей в Django Admin
│   ├── migrations/
│   └── templates/storage/
│       ├── index.html           # Список хранилищ
│       ├── create_storage.html  # Форма создания хранилища
│       └── storage_detail.html  # Содержимое хранилища + загрузка файлов
│
├── accounts/                # Приложение авторизации
│   ├── views.py             # register, logout_view
│   ├── urls.py              # Маршруты авторизации
│   ├── migrations/
│   └── templates/accounts/
│       ├── login.html       # Форма входа
│       └── register.html    # Форма регистрации
│
├── manage.py
└── README.md
```

---

## Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone <url>
cd repozitari
```

### 2. Создать и активировать виртуальное окружение

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Установить зависимости

```bash
pip install django psycopg2-binary django-storages boto3 django-debug-toolbar
```

### 4. Настроить переменные окружения

Создать файл `.env` в корне проекта (или прописать переменные в системе):

```env
django_secret_key_cloude_store=your-secret-key
db_name=your_db_name
db_user=your_db_user
db_password=your_db_password
access_key_django_s3=your_minio_access_key
secret_key_django_s3=your_minio_secret_key
```

### 5. Запустить PostgreSQL и создать базу данных

```sql
CREATE DATABASE your_db_name;
```

База данных доступна по адресу `localhost:54608` (можно изменить в `config/settings.py`).

### 6. Запустить MinIO

```bash
minio server ./data --console-address ":9001"
```

Создать бакет `second-s3-holder` через веб-консоль MinIO (`http://127.0.0.1:9001`).

### 7. Применить миграции

```bash
python manage.py migrate
```

### 8. Создать суперпользователя (опционально)

```bash
python manage.py createsuperuser
```

### 9. Запустить сервер разработки

```bash
python manage.py runserver
```

Приложение доступно по адресу: `http://127.0.0.1:8000`

---

## Маршруты (URL)

### Хранилище (`storage`)

| Метод | URL | Описание |
|---|---|---|
| GET | `/` | Список хранилищ пользователя |
| GET / POST | `/create/` | Создание нового хранилища |
| GET / POST | `/storage/<id>/` | Просмотр и загрузка файлов |
| POST | `/storage/<id>/delete/` | Удаление файла |

### Авторизация (`accounts`)

| Метод | URL | Описание |
|---|---|---|
| GET / POST | `/register/` | Регистрация |
| GET / POST | `/login/` | Вход |
| GET | `/logout/` | Выход |

---

## Модели данных

### `FileStorage` — хранилище (папка)

| Поле | Тип | Описание |
|---|---|---|
| `name` | TextField | Название хранилища |
| `description` | TextField | Описание |
| `created_at` | DateTimeField | Дата создания (авто) |
| `updated_at` | DateTimeField | Дата обновления (авто) |
| `user` | ForeignKey(User) | Владелец |

### `StorageItem` — файл внутри хранилища

| Поле | Тип | Описание |
|---|---|---|
| `file` | FileField | Файл (загружается в S3, путь `uploads/`) |
| `storage` | ForeignKey(FileStorage) | Родительское хранилище |

При удалении записи `StorageItem` файл автоматически удаляется из S3 через Django-сигнал `pre_delete`.

---

## Переменные окружения

| Переменная | Описание |
|---|---|
| `django_secret_key_cloude_store` | Секретный ключ Django |
| `db_name` | Имя базы данных PostgreSQL |
| `db_user` | Пользователь PostgreSQL |
| `db_password` | Пароль PostgreSQL |
| `access_key_django_s3` | Access Key для MinIO/S3 |
| `secret_key_django_s3` | Secret Key для MinIO/S3 |
