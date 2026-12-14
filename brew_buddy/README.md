# BrewBuddy — Coffee Shop Website

A beginner-friendly full-stack coffee shop project built with HTML, CSS, JavaScript, Django and SQLite.

## Features
- Responsive coffee shop home page and public menu
- Menu-item CRUD: create, view, edit and delete
- Search menu items
- Staff-only menu management (Django authentication)
- Django admin panel
- SQLite database for local development

## Requirements
- Python 3.10+
- pip
- VS Code (recommended)

## Run locally (Windows PowerShell)

```powershell
# 1. Open this folder in VS Code / terminal
py -m venv .venv

# 2. Activate environment
.\.venv\Scripts\Activate.ps1

# If PowerShell blocks activation, use Command Prompt:
# .venv\Scripts\activate.bat

# 3. Install packages
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Create database tables
python manage.py makemigrations cafe
python manage.py migrate

# 5. Create a staff account
python manage.py createsuperuser

# 6. Start server
python manage.py runserver
```

Open http://127.0.0.1:8000/

Log in at `/accounts/login/` with the superuser account to manage menu items.
Admin panel: `/admin/`

## CRUD walkthrough
1. Log in using your staff account.
2. Open **Manage Menu**.
3. Select **Add a menu item** to create a coffee/product.
4. Use **Edit** to update its name, description, category or price.
5. Use **Delete** to remove an item (confirmation page appears).
6. Open **Menu** to see the public menu.

## Project structure

```text
brew_buddy/
├── manage.py
├── requirements.txt
├── brew_buddy/          # Django project settings and URLs
├── cafe/                # Main app, model, views, forms and admin
│   ├── migrations/
│   └── templates/cafe/
├── templates/registration/
└── static/
    ├── css/
    └── js/
```

## Database
The project uses SQLite locally. Django creates `db.sqlite3` after `migrate`.
For a production deployment, use the hosting provider's PostgreSQL database and configure
`DATABASE_URL` / environment variables in settings. Never commit passwords or secret keys.

## Recruiter presentation (60–90 seconds)
" I built BrewBuddy, a responsive coffee shop website using HTML, CSS, JavaScript and Django.
Customers can browse the menu and search items. Staff members sign in and manage menu items
using CRUD operations. Django handles URL routing, views, forms, validation and database
operations through its ORM. I used SQLite during development and Django authentication to
protect management pages."

## Suggested improvements after the core project
- Add customer orders and order status
- Add product images / image upload
- Add pagination and category filters
- Deploy with PostgreSQL, environment variables and HTTPS
