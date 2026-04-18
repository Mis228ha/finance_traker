<div align="center">

# 💰 FinTracker

**RU** | [EN](#-fintracker-1)

Веб-приложение для учёта личных финансов на Django.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square)
![Django](https://img.shields.io/badge/Django-5.0-green?style=flat-square)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

</div>

---

## 📋 О проекте

FinTracker — это чистый и удобный трекер личных финансов. Позволяет вести учёт доходов и расходов, создавать категории, смотреть аналитику и графики.

---

## ✨ Функционал

- 👤 Регистрация, вход и выход из аккаунта
- 💸 Добавление доходов и расходов
- 🏷 Создание категорий с иконками
- 🔍 Фильтрация по дате, типу и категории
- 📊 Дашборд с графиками (Chart.js)
- 💱 Выбор валюты — ₽ $ € ₸ £
- 🔄 Авто-очистка данных 1-го числа каждого месяца
- 🗑 Ручная очистка доходов / расходов / всего
- 📱 Адаптивный дизайн (мобильные устройства)

---

## 🛠 Стек технологий

| Компонент | Технология |
|-----------|------------|
| Backend | Python 3.11, Django 5.0 |
| База данных | SQLite + Django ORM |
| Frontend | Bootstrap 5.3, Chart.js |
| Стили | CSS с переменными (Modern CSS) |

---

## 🚀 Запуск проекта

### 1. Клонировать репозиторий
```bash
git clone https://github.com/ВАШ_НИК/finance-tracker.git
cd finance-tracker
```

### 2. Создать виртуальное окружение
```bash
# Linux / macOS
python -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Установить зависимости
```bash
pip install -r requirements.txt
```

### 4. Настроить переменные окружения
```bash
# Linux / macOS
cp .env.example .env

# Windows
copy .env.example .env
```

### 5. Применить миграции
```bash
python manage.py migrate
```

### 6. Запустить сервер
```bash
python manage.py runserver
```

Открой в браузере: **http://127.0.0.1:8000**

---

## 📁 Структура проекта

```
finance_tracker/
├── finance_tracker/    # Настройки Django
│   ├── settings.py
│   ├── urls.py
│   ├── middleware.py
│   └── context_processors.py
├── users/              # Авторизация и профиль
├── transactions/       # CRUD транзакций
├── categories/         # Управление категориями
├── analytics/          # Дашборд и графики
├── templates/          # HTML шаблоны
├── static/             # CSS и JS
│   ├── css/main.css
│   └── js/main.js
├── manage.py
├── requirements.txt
└── .env.example
```

---

## 📸 Скриншоты

> Добавь скриншоты в папку `screenshots/`

<!-- ![Дашборд](screenshots/dashboard.png) -->
<!-- ![Транзакции](screenshots/transactions.png) -->
<!-- ![Категории](screenshots/categories.png) -->

---

## 👤 Автор

Сделано как учебный проект для портфолио.

---

---

<div align="center">

# 💰 FinTracker

[RU](#-fintracker) | **EN**

A web application for personal finance tracking built with Django.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square)
![Django](https://img.shields.io/badge/Django-5.0-green?style=flat-square)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

</div>

---

## 📋 About

FinTracker is a clean and simple personal finance tracker. Track your income and expenses, create categories, and view analytics with charts.

---

## ✨ Features

- 👤 User registration, login and logout
- 💸 Add income and expense transactions
- 🏷 Create categories with emoji icons
- 🔍 Filter by date, type and category
- 📊 Dashboard with charts (Chart.js)
- 💱 Currency selection — ₽ $ € ₸ £
- 🔄 Auto-reset data on the 1st of every month
- 🗑 Manual clear — income / expenses / all
- 📱 Responsive design for mobile devices

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Python 3.11, Django 5.0 |
| Database | SQLite + Django ORM |
| Frontend | Bootstrap 5.3, Chart.js |
| Styles | Modern CSS with variables |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/finance-tracker.git
cd finance-tracker
```

### 2. Create virtual environment
```bash
# Linux / macOS
python -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
# Linux / macOS
cp .env.example .env

# Windows
copy .env.example .env
```

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Start the server
```bash
python manage.py runserver
```

Open in browser: **http://127.0.0.1:8000**

---

## 📁 Project Structure

```
finance_tracker/
├── finance_tracker/    # Django config
│   ├── settings.py
│   ├── urls.py
│   ├── middleware.py
│   └── context_processors.py
├── users/              # Auth and profile
├── transactions/       # Transaction CRUD
├── categories/         # Category management
├── analytics/          # Dashboard and charts
├── templates/          # HTML templates
├── static/             # CSS and JS
│   ├── css/main.css
│   └── js/main.js
├── manage.py
├── requirements.txt
└── .env.example
```

---

## 📸 Screenshots

> Add screenshots to the `screenshots/` folder

<!-- ![Dashboard](screenshots/dashboard.png) -->
<!-- ![Transactions](screenshots/transactions.png) -->
<!-- ![Categories](screenshots/categories.png) -->

---

## 👤 Author

Built as a portfolio project.

---

## 📄 License

MIT License