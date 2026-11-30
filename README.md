# Task Manager

A Django web application for managing tasks in an IT company: workers, positions, task types and tasks.

## Features

- Dashboard with task, worker, position and task type counters
- Login and logout
- Lists and detail pages for tasks, workers, positions and task types
- Create, update and delete for tasks, workers, positions and task types
- Search tasks by name
- Django admin panel

## Tech stack

- Python 3.13
- Django
- SQLite
- HTML, CSS (custom templates)
- flake8 for code style

## Getting started

```
git clone https://github.com/yurii-popach/task-manager.git
cd task-manager
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

On macOS/Linux, activate the environment with `source venv/bin/activate`.

Open http://127.0.0.1:8000/ in your browser.

## Tests

```
python manage.py test
flake8
```

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Tasks
![Tasks](screenshots/tasks.png)

### Workers
![Workers](screenshots/workers.png)

### Positions
![Positions](screenshots/positions.png)

### Task types
![Task types](screenshots/task-types.png)
