# Bibas Pokhrel — Portfolio Website

A multi-page personal portfolio built with Django backend and a dark techy aesthetic.

## Features
- Multi-section SPA: Hero, About, Experience, Projects, Education, Certifications, Contact
- Animated skill bars, timeline, scroll progress
- Custom cursor, floating terminal card
- **Contact form** with Django backend — saves messages to SQLite DB
- Admin panel to view all contact messages
- Fully responsive

---

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py migrate
```

### 3. Create admin user (to view contact messages)
```bash
python manage.py createsuperuser
```

### 4. Run the server
```bash
python manage.py runserver
```

### 5. Visit the site
- Portfolio: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

---

## Contact Form
- Messages are saved to SQLite database
- View them at `/admin/` → Contact Messages
- To enable real email sending, update `settings.py`:
  - Change `EMAIL_BACKEND` to `django.core.mail.backends.smtp.EmailBackend`
  - Fill in `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` (use Gmail App Password)

---

## Deployment (Production)
1. Set `DEBUG = False` in settings.py
2. Set a strong `SECRET_KEY`
3. Run `python manage.py collectstatic`
4. Use gunicorn + nginx or deploy to Railway/Render/Heroku
