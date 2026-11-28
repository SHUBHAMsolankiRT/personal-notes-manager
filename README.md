# 📝 Personal Notes Manager

A Django web app to create, categorize, search and manage personal notes. Every user gets a private dashboard.

Mini project — B.Tech Computer Science & Engineering, Faculty of Technology, VMSBUTU, Dehradun.

## Features
- Signup, login and logout (Django authentication)
- Personal dashboard: users only see their own notes
- Add, view, edit and delete notes
- Categories: Study, Work, Personal
- Search by title, content or category
- Responsive UI with dark mode

## Tech Stack
Python 3 · Django · SQLite · HTML5 · CSS3 · JavaScript

## Screenshots

| Sign up | Login |
|---|---|
| ![Signup](screenshots/signup.png) |  ![Login](screenshots/login.png) |

| Dashboard | Add Note |
|---|---|
| ![Dashboard](screenshots/dashboard.png) | ![Add Note](screenshots/add-note.png) |

| Edit Note | View Note |
|---|---|
| ![Edit Note](screenshots/edit-note.png) | ![View Note](screenshots/view-note.png) |

## Run Locally
```bash
git clone https://github.com/SHUBHAMsolankiRT/personal-notes-manager.git
cd personal-notes-manager
python -m venv venv
venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Run Tests
```bash
python manage.py test
```

## Project Structure
- `notes/models.py` – AddNotes model
- `notes/views.py` – authentication, dashboard, CRUD, search and filter
- `notes/urls.py` – routes
- `notes/templates/` – HTML templates
- `notes/static/` – CSS and JS
