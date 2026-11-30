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
![Dashboard](https://github.com/user-attachments/assets/f0e31f60-31c2-464c-804c-1455bb22ab0a)

### Tasks
![Tasks](https://github.com/user-attachments/assets/8d0ada04-5c51-4c0a-b1fc-98bbfbef9397)

### Workers
![Workers](https://github.com/user-attachments/assets/ffd4f33d-4fec-4390-a594-bb09c7c1fe24)

### Positions
![Positions](https://github.com/user-attachments/assets/315f3faf-47e1-4529-8954-0611d83dd283)

### Task types
![Task types](https://github.com/user-attachments/assets/170d97a1-52dc-4309-8272-dc5f0d736a9b)
