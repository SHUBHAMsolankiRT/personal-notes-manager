# Personal Notes Manager (Django)

Mini project — B.Tech CSE. Features: signup/login/logout, per-user dashboard, add / view / edit / delete notes,
categories (Study, Work, Personal), search + category filter, responsive UI, dark mode.

## Run
```bash
python -m venv venv
venv\Scripts\activate        # Windows   (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optional, for /admin
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Test
```bash
python manage.py test
```

## Structure
- `notes/models.py` – AddNotes model (user, title, category, content, timestamps)
- `notes/views.py` – auth, dashboard, CRUD, search/filter
- `notes/urls.py` – routes (same names as the report)
- `notes/templates/` – login, Dashboard, AddNotes, EditNotes, ViewNote
