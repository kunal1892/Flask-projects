# Flask Todo App

A clean, beginner-friendly Flask project demonstrating core concepts.

## Project Structure

```
flask_project/
├── app.py                  # Main application
├── requirements.txt
├── templates/
│   ├── base.html           # Base layout (template inheritance)
│   ├── index.html          # Task list page
│   └── about.html          # About page
└── static/
    ├── css/style.css
    └── js/main.js
```

## Features

- ✅ Add / delete / toggle tasks
- 💬 Flash messages (success, error, info)
- 🎨 Jinja2 template inheritance
- 📦 Static file serving (CSS + JS)
- 🔌 JSON API endpoint at `/api/tasks`

## Setup & Run

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Open your browser at **http://127.0.0.1:5000**

## API

| Method | Endpoint       | Description        |
|--------|----------------|--------------------|
| GET    | `/`            | Task list page     |
| POST   | `/add`         | Add a task         |
| GET    | `/toggle/<id>` | Toggle task status |
| GET    | `/delete/<id>` | Delete a task      |
| GET    | `/api/tasks`   | JSON list of tasks |
