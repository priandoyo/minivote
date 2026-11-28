# MiniVote — Community Voting Application

A simple web-based community voting application built with Python, Django, SQLite, Bootstrap, and Chart.js.

| Resource | Link |
|---|---|
| GitHub repository | https://github.com/priandoyo/minivote |
| Live application | https://minivote.onrender.com |
| Application screenshot | [minivote-render.png](minivote-render.png) |

## Application Preview

![MiniVote application running on Render](minivote-render.png)

*MiniVote running on Render, demonstrating candidates, vote counts, and voting confirmation.*

---

## 1. Project Overview

MiniVote is a simple community voting application that allows registered users to participate in an online poll. Users can register, log in, view candidates, add candidates, cast one vote, and see the current results.

The project is designed as a hands-on learning exercise in web application development, database design, authentication, business rules, data visualization, version control, and cloud deployment.

### Business Objectives

- Provide a simple online platform for community voting.
- Allow users to register and participate in voting.
- Allow users to add candidates.
- Display voting results and identify the current winner.

### Key Features

| Feature | Description |
|---|---|
| User registration | Create an account with a name and password. |
| Authentication | Log in and log out using Django authentication. |
| Candidate management | Logged-in users can add candidate names. |
| Candidate listing | View available candidates. |
| Voting | Each registered user can submit one vote. |
| Vote validation | Prevent a user from voting more than once. |
| Vote counting | Calculate votes for each candidate. |
| Results dashboard | View current candidate vote counts and results. |
| Winner identification | Identify the candidate with the highest vote count. |

---

## 2. Business and Functional Requirements

### User Requirements

1. Register using a name and password.
2. Log in using registered credentials.
3. Log out of the application.
4. Access the voting dashboard after login.
5. Add new candidates.
6. View available candidates.
7. Vote for one candidate.
8. View voting results and the current winner.

### Functional Requirements

| ID | Requirement | Description |
|---|---|---|
| FR-01 | User registration | Create a user account. |
| FR-02 | User authentication | Validate user credentials. |
| FR-03 | Candidate management | Allow logged-in users to add candidates. |
| FR-04 | Voting | Allow each registered user to submit one vote. |
| FR-05 | Vote validation | Prevent duplicate voting. |
| FR-06 | Vote counting | Calculate votes for each candidate. |
| FR-07 | Results dashboard | Display voting results. |
| FR-08 | Winner identification | Identify the candidate with the highest vote count. |

### Business Rules

- A user must have an account before voting.
- Each user can vote only once.
- Each vote is associated with one candidate.
- Any logged-in user can add candidates.
- Logged-in users can view voting results.
- The candidate with the highest number of votes is the current winner.

### Non-Functional Requirements

- Simple and user-friendly interface.
- Browser-based access.
- Passwords securely hashed by Django authentication.
- Voting records stored in a database.
- Support multiple registered users.
- Results reflect submitted votes when the dashboard is refreshed.

---

## 3. Application Architecture

MiniVote uses a traditional Django web application architecture.

```text
                Users
                  |
                  v
             Web Browser
                  |
                  v
          Django Application
           /       |       \
          v        v        v
      Accounts  Candidates  Voting
          \        |        /
           \       |       /
                  v
              Django ORM
                  |
                  v
                SQLite
                  |
                  v
          Results Dashboard
                  |
                  v
               Chart.js
```

### Architecture Components

| Component | Technology | Responsibility |
|---|---|---|
| Presentation | HTML, Bootstrap | User interface |
| Backend | Python, Django | Application logic |
| Authentication | Django Auth | Registration, login and sessions |
| Data access | Django ORM | Database operations |
| Database | SQLite | Store users, candidates and votes |
| Visualization | Chart.js | Voting result charts |
| Source control | Git, GitHub | Version control |
| Development environment | GitHub Codespaces | Cloud development |
| Hosting | Render | Application deployment |
| Application server | Gunicorn | Run Django in deployment |
| Static file serving | WhiteNoise | Serve collected static files |

### Repository Structure

```text
minivote/
├── manage.py
├── requirements.txt
├── build.sh
├── start.sh
├── minivote/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── polls/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── tests.py
│   └── migrations/
└── templates/
    └── home.html
```

This is an indicative structure of the project. Django-generated files and migration files are also part of the repository.

---

## 4. Database Design

MiniVote uses SQLite, a relational database stored in a local database file. Django ORM provides the interface between Python application code and the database.

### Main Entities

**User**

The application uses Django's built-in user model.

| Field | Description |
|---|---|
| id | User identifier |
| username | Registered user name |
| password | Hashed password |

**Candidate**

| Field | Type | Description |
|---|---|---|
| id | BigAutoField | Candidate identifier |
| name | CharField | Candidate name |
| created_by | ForeignKey | User who created the candidate |
| created_at | DateTimeField | Creation timestamp |

**Vote**

| Field | Type | Description |
|---|---|---|
| id | BigAutoField | Vote identifier |
| voter | OneToOneField | User who submitted the vote |
| candidate | ForeignKey | Selected candidate |
| created_at | DateTimeField | Vote timestamp |

### Entity Relationships

- One user can create multiple candidates.
- One user can submit at most one vote.
- One candidate can receive multiple votes.
- Each vote references one candidate.

The `OneToOneField` on the vote's `voter` relationship enforces a database uniqueness constraint for each voter.

---

# 5. Hands-on Workshop: Build and Deploy MiniVote

This workshop uses GitHub Codespaces as the development environment and Render as the hosting platform.

## Workshop Objectives

Participants will learn how to:

1. Create a Django project and application.
2. Understand Django project structure and settings.
3. Implement registration and authentication.
4. Design relational database models.
5. Implement candidate management.
6. Apply voting business rules.
7. Count votes and present results.
8. Use Git and GitHub for version control.
9. Deploy a Django application to Render.

### Prerequisites

- A GitHub account.
- Basic Python knowledge.
- Basic HTML and CSS knowledge.
- Familiarity with command-line operations.
- A modern web browser.

### Tools

| Tool | Purpose |
|---|---|
| GitHub | Store source code |
| GitHub Codespaces | Cloud development environment |
| Python | Programming language |
| Django | Web framework |
| SQLite | Relational database |
| Bootstrap | User interface |
| Chart.js | Data visualization |
| Render | Cloud hosting |

---

## Phase 1 — Project Setup

### Step 1. Create a GitHub Repository

Open [GitHub](https://github.com/) and create a repository.

Example settings:

```text
Repository name: minivote
Description: Simple Community Voting Application
Visibility: Public
```

Initialize the repository with a README.

### Step 2. Open GitHub Codespaces

Open the repository and select:

```text
Code → Codespaces → Create codespace on main
```

When the Codespace is ready, open the terminal and check the installed tools:

```bash
python --version
git --version
```

### Step 3. Install Django

```bash
pip install django
python -m django --version
```

Create or update `requirements.txt` with the deployment dependencies:

```text
Django>=6.1,<6.2
gunicorn
whitenoise
```

Install the requirements:

```bash
pip install -r requirements.txt
```

### Step 4. Create the Django Project

From the repository root:

```bash
django-admin startproject minivote .
```

The dot at the end tells Django to create the project in the current directory.

Key files:

- `settings.py`: Project configuration.
- `urls.py`: URL routing.
- `wsgi.py`: WSGI application entry point.
- `asgi.py`: ASGI application entry point.
- `manage.py`: Django command-line utility.

### Step 5. Create the Polls Application

```bash
python manage.py startapp polls
```

A Django project can contain multiple applications. For MiniVote, the `polls` application contains the core voting functionality.

Register the application in `minivote/settings.py`:

```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "polls",
]
```

### Step 6. Configure Templates

Create the templates directory:

```bash
mkdir templates
