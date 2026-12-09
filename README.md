# Task Manager

A Django web application for managing tasks in an IT company: workers, positions, task types and tasks.

## Live Demo

- **Live URL:** https://task-manager-1jte.onrender.com
- **Test account:** `user` / `user12345`

## Features

- Dashboard with task, worker, position and task type counters and a page visit counter
- Login and logout
- Lists (with pagination) and detail pages for tasks, workers, positions and task types
- Create, update and delete for tasks, workers, positions and task types
- Worker position is optional and may be unassigned
- A task type that is used by tasks cannot be deleted
- Search tasks by name
- Only assignees and staff can mark a task as completed
- Django admin panel

## Tech stack

- Python 3.13+
- Django
- SQLite
- Gunicorn & WhiteNoise
- Bootstrap 4, django-crispy-forms and custom HTML/CSS templates
- flake8 for code style

## Getting started

### Prerequisites

Python 3.13 or newer and Git.

### Step 1. Clone the repository

```
git clone [https://github.com/yurii-popach/task-manager.git](https://github.com/yurii-popach/task-manager.git)
cd task-manager
```

### Step 2. Create and activate a virtual environment

```
python -m venv venv
```

Windows (PowerShell):

```
venv\Scripts\activate
```

macOS / Linux:

```
source venv/bin/activate
```

### Step 3. Install dependencies

```
pip install -r requirements.txt
```

### Step 4. Apply database migrations

```
python manage.py migrate
```

### Step 5. Create an administrator account

You will be asked for a username and a password:

```
python manage.py createsuperuser
```

### Step 6. Run the development server

```
python manage.py runserver
```

### Step 7. Open the site

Open http://127.0.0.1:8000/ in your browser and log in with the account from step 5.

### First steps in the app

Create positions and task types first, then workers, then tasks. The admin panel is available at http://127.0.0.1:8000/admin/.

## Tests

```
python manage.py test
flake8
```

## Screenshots

### Login

![Login](https://github.com/user-attachments/assets/671766be-fae8-4334-bb44-96514ba76a07)

### Dashboard

![Dashboard](https://github.com/user-attachments/assets/aa66868f-ca70-4efb-beeb-f345af7e2b70)

### Tasks

![Tasks](https://github.com/user-attachments/assets/f2c2645a-0ae1-4511-a38c-c9b2340738ff)

### Workers

![Workers](https://github.com/user-attachments/assets/1c644ce8-5e76-4018-96f6-2486606558dd)

### Positions

![Positions](https://github.com/user-attachments/assets/43727bdb-3e95-4e54-9945-93cb662ade17)

### Task types

![Task types](https://github.com/user-attachments/assets/393c33e7-baf7-441a-842a-c21df648fe20)

## Database structure

![Database structure](https://github.com/user-attachments/assets/5f9676ba-72fe-4784-b723-43130703180c)
