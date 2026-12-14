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

