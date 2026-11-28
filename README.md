# MiniVote – Community Voting Application

A simple web-based community voting application built with Python, Django, SQLite, Bootstrap, and Chart.js.

**GitHub Repository:** https://github.com/priandoyo/minivote  
**Live Application:** https://minivote.onrender.com

---

## 1. Project Overview

MiniVote is a simple community voting application that allows registered users to participate in an online election.

Users can register, log in, view available candidates, add new candidates, cast their votes, and monitor the voting results through a dashboard.

The application demonstrates fundamental concepts of web application development, including user authentication, database management, CRUD operations, business rules, and data visualization.

### Business Objectives

- Provide a simple online platform for community voting.
- Allow users to register and participate in voting.
- Allow users to add candidates.
- Display voting results and identify the current winner.

### Key Features

| Feature | Description |
|---|---|
| User Registration | Users create accounts using their name and password. |
| User Authentication | Registered users can log in and log out. |
| Candidate Management | Logged-in users can add candidates. |
| Candidate Listing | Users can view available candidates. |
| Voting | Each registered user can vote for one candidate. |
| Vote Validation | Prevents users from voting more than once. |
| Vote Counting | Automatically calculates votes for each candidate. |
| Results Dashboard | Displays candidate results and voting statistics. |
| Winner Identification | Identifies the candidate with the highest number of votes. |

---

## 2. Business and Functional Requirements

### 2.1 User Requirements

The application supports the following user activities:

1. Register using a name and password.
2. Log in using registered credentials.
3. Log out from the application.
4. Access the voting dashboard after login.
5. Add new candidates.
6. View all available candidates.
7. Vote for one candidate.
8. View voting results and the current winner.

### 2.2 Functional Requirements

| ID | Requirement | Description |
|---|---|---|
| FR-01 | User Registration | Create a new user account. |
| FR-02 | User Authentication | Validate user credentials. |
| FR-03 | Candidate Management | Allow logged-in users to add candidates. |
| FR-04 | Voting | Allow each registered user to submit one vote. |
| FR-05 | Vote Validation | Prevent duplicate voting. |
| FR-06 | Vote Counting | Calculate votes for each candidate. |
| FR-07 | Results Dashboard | Display voting statistics and results. |
| FR-08 | Winner Identification | Identify the candidate with the highest vote count. |

### 2.3 Business Rules

- Every voter must have an account.
- Each registered user can vote only once.
- Every vote must be associated with one candidate.
- Any logged-in user can add candidates.
- All logged-in users can view voting results.
- The candidate with the highest number of votes is the current winner.

### 2.4 Non-Functional Requirements

- Simple and user-friendly interface.
- Web-based application accessible through a browser.
- Passwords securely hashed using Django authentication.
- Voting records stored in a relational database.
- Support multiple registered users.
- Results automatically reflect newly submitted votes.

---

## 3. Application Architecture

MiniVote uses a traditional Django web application architecture.

### Architecture Overview

```text
             Users
               |
               v
        Web Browser
               |
               v
       Django Application
               |
       +-------+-------+
       |       |       |
       v       v       v
   Accounts Candidates Voting
       |       |       |
       +-------+-------+
               |
               v
          Django ORM
               |
               v
            SQLite
               |
               v
        Results Dashboard
               |
          Chart.js
```

### Architecture Components

| Component | Technology | Responsibility |
|---|---|---|
| Presentation | HTML, Bootstrap | User interface |
| Backend | Python, Django | Application logic |
| Authentication | Django Auth | Registration and login |
| Data Access | Django ORM | Database operations |
| Database | SQLite | Store users, candidates and votes |
| Visualization | Chart.js | Voting result visualization |
| Hosting | Render | Application deployment |
| Source Control | GitHub | Version control and collaboration |

### Application Structure

The repository contains approximately 14 source and configuration files, with an estimated 250+ lines of application code.

```text
minivote/
│
├── manage.py
├── requirements.txt
├── build.sh
├── start.sh
│
├── minivote/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── polls/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── tests.py
│   └── migrations/
│
└── templates/
    └── home.html
```

The structure above illustrates the main Django project components; generated migration files and other supporting files may also be present.

---

## 4. Database Design

MiniVote uses SQLite as its relational database.

Django ORM provides the interface between application logic and database tables.

### 4.1 Database Entities

The application uses three main data entities:

**User**

Django's built-in authentication model stores registered users.

| Field | Description |
|---|---|
| id | User identifier |
| username | Registered user name |
| password | Securely hashed password |

**Candidate**

Stores the candidates participating in the voting process.

| Field | Type | Description |
|---|---|---|
| id | BigAutoField | Candidate identifier |
| name | CharField | Candidate name |
| created_by | ForeignKey | User who created the candidate |
| created_at | DateTimeField | Candidate creation timestamp |

**Vote**

Stores submitted votes.

| Field | Type | Description |
|---|---|---|
| id | BigAutoField | Vote identifier |
| voter | OneToOneField | User who submitted the vote |
| candidate | ForeignKey | Selected candidate |
| created_at | DateTimeField | Vote submission timestamp |

### 4.2 Entity Relationship Diagram

```text
       USER
   +-----------+
   | id        |
   | username  |
   | password  |
   +-----------+
      |     |
      |     |
      v     v
 CANDIDATE  VOTE
 +--------+ +-----------+
 | id     | | id        |
 | name   | | voter_id  |
 | created| | candidate |
 | _by_id | | _id       |
 +--------+ | created_at|
      |     +-----------+
      |          |
      +----------+
```

Relationships:

- One user can create multiple candidates.
- One user can submit only one vote.
- One candidate can receive multiple votes.
- Each vote references one candidate.

### 4.3 Duplicate Voting Prevention

The application uses Django's `OneToOneField` for the voter relationship in the Vote model.

This creates a database-level uniqueness constraint, ensuring that one user cannot have multiple vote records.

The voting process also handles database integrity errors when a duplicate vote is submitted.

---

# 5. Hands-on Workshop: Building MiniVote

This section provides a practical walkthrough for developing and deploying MiniVote using GitHub Codespaces.

## Workshop Objectives

By completing this workshop, participants will understand how to:

1. Create a Django web application.
2. Understand Django project and application structures.
3. Implement user registration and authentication.
4. Design relational database models.
5. Implement CRUD operations.
6. Apply business rules to voting transactions.
7. Generate voting results.
8. Deploy a Django application to a cloud hosting platform.

### Prerequisites

- GitHub account.
- Basic Python programming knowledge.
- Basic understanding of HTML and CSS.
- Familiarity with command-line operations.
- Internet browser.

### Workshop Tools

| Tool | Purpose |
|---|---|
| GitHub | Source code repository |
| GitHub Codespaces | Cloud development environment |
| Python | Programming language |
| Django | Web application framework |
| SQLite | Relational database |
| Bootstrap | Frontend interface |
| Chart.js | Data visualization |
| Render | Cloud hosting |

---

## Step 1. Create a GitHub Repository

Open GitHub:

https://github.com/

Create a new repository.

Example:

```text
Repository name: minivote
Description: Simple Community Voting Application
Visibility: Public
```

Initialize the repository with a README file.

## Step 2. Open GitHub Codespaces

Open your repository.

Select:

```text
Code → Codespaces → Create codespace on main
```

GitHub Codespaces provides a cloud-based development environment with a terminal and Visual Studio Code interface.

Once the environment is ready, open the terminal.

Check Python:

```bash
python --version
```

Check Git:

```bash
git --version
```

## Step 3. Install Django

Install Django using pip:

```bash
pip install django
```

Verify the installation:

```bash
python -m django --version
```

Create the dependency file:

```bash
pip freeze > requirements.txt
```

For this project, the production requirements are:

```text
Django>=6.1,<6.2
gunicorn
whitenoise
```

## Step 4. Create the Django Project

Create a Django project:

```bash
django-admin startproject minivote .
```

The command creates the main Django project configuration.

The project contains:

- `settings.py`: Application configuration.
- `urls.py`: URL routing.
- `wsgi.py`: WSGI application entry point.
- `asgi.py`: ASGI application entry point.

## Step 5. Create the Polls Application

Create a Django application:

```bash
python manage.py startapp polls
```

A Django project can contain multiple applications.

For MiniVote, the `polls` application contains the core voting functionality.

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

## Step 6. Configure Templates

Create a templates directory:

```bash
mkdir templates
```

Configure the template directory in `settings.py`:

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
```

Templates are used to generate the application's HTML pages.

## Step 7. Design the Database Models

Open:

```text
polls/models.py
```

Create two application models: Candidate and Vote.

```python
from django.conf import settings
from django.db import models


class Candidate(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


class Vote(models.Model):

    voter = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    candidate = models.ForeignKey(
        Candidate,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.voter} -> {self.candidate}"
```

The User model is provided by Django's built-in authentication framework.

## Step 8. Create Database Migrations

Django uses migrations to translate model definitions into database tables.

Run:

```bash
python manage.py makemigrations
```

Apply the migrations:

```bash
python manage.py migrate
```

Django creates the necessary database tables in SQLite.

The default database file is:

```text
db.sqlite3
```

## Step 9. Implement User Authentication

MiniVote uses Django's built-in authentication framework.

The application provides:

- User registration.
- User login.
- User logout.
- Password hashing.
- Session management.

The registration process uses:

```python
User.objects.create_user(
    username=name,
    password=password
)
```

Django automatically hashes the password before storing it.

Authentication uses:

```python
user = authenticate(
    request,
    username=name,
    password=password
)
```

Successful authentication creates a login session.

## Step 10. Implement Candidate Management

Candidate management allows registered users to add candidates.

The application uses Django ORM:

```python
Candidate.objects.get_or_create(
    name=name,
    defaults={
        "created_by": request.user
    }
)
```

This avoids creating duplicate candidate names.

The application also limits the candidate list to five candidates.

## Step 11. Implement the Voting Functionality

The voting function receives the selected candidate and the authenticated user.

Example:

```python
Vote.objects.create(
    voter=request.user,
    candidate=candidate
)
```

The application validates that:

1. The user is authenticated.
2. The selected candidate exists.
3. The user has not voted previously.

The OneToOneField constraint prevents duplicate voting at the database level.

## Step 12. Implement Vote Counting

Django ORM provides aggregation capabilities for calculating vote counts.

Example:

```python
from django.db.models import Count

candidates = Candidate.objects.annotate(
    vote_count=Count("vote")
).order_by("-vote_count", "name")
```

This query calculates the number of votes received by each candidate.

The application can use these results to display the current ranking.

## Step 13. Build the Results Dashboard

The dashboard presents:

- Available candidates.
- Number of votes per candidate.
- Total votes.
- Voting status.
- Current results.

Bootstrap provides the interface components, including cards, forms, buttons, and progress bars.

Chart.js can be used to visualize voting results.

Example of a simple Chart.js visualization:

```javascript
new Chart(ctx, {
    type: "bar",
    data: {
        labels: candidateNames,
        datasets: [{
            label: "Number of Votes",
            data: voteCounts
        }]
    }
});
```

The chart displays the number of votes received by each candidate.

## Step 14. Configure URL Routing

The main URL configuration is located in:

```text
minivote/urls.py
```

The application provides these routes:

| URL | Function |
|---|---|
| `/` | Voting dashboard |
| `/register/` | User registration |
| `/login/` | User login |
| `/logout/` | User logout |
| `/candidate/add/` | Add candidate |
| `/vote/` | Submit vote |
| `/admin/` | Django administration interface |

## Step 15. Run the Application Locally

Start the Django development server:

```bash
python manage.py runserver
```

Open the forwarded port 8000 in GitHub Codespaces.

The application should be accessible through the browser.

Test the following:

1. Register a new user.
2. Log in.
3. Add candidates.
4. Submit a vote.
5. Verify the vote count.
6. Attempt to vote again.
7. Verify that duplicate voting is rejected.

## Step 16. Prepare for Deployment

For production-style hosting, MiniVote uses:

- Gunicorn as the application server.
- WhiteNoise for static file serving.
- Environment variables for configuration.
- Django migrations during application startup.

Update `requirements.txt`:

```text
Django>=6.1,<6.2
gunicorn
whitenoise
```

Configure WhiteNoise in `settings.py`:

```python
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    # Other middleware
]
```

Configure static files:

```python
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
```

## Step 17. Create the Build Script

Create:

```bash
touch build.sh
```

Add:

```bash
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
```

Make it executable:

```bash
chmod +x build.sh
```

## Step 18. Create the Start Script

Create:

```bash
touch start.sh
```

Add:

```bash
#!/usr/bin/env bash
set -o errexit

python manage.py migrate

exec gunicorn minivote.wsgi:application --bind 0.0.0.0:$PORT
```

Make it executable:

```bash
chmod +x start.sh
```

The start script applies database migrations before launching Gunicorn.

## Step 19. Push the Application to GitHub

Check the current Git status:

```bash
git status
```

Add the changes:

```bash
git add .
```

Commit:

```bash
git commit -m "Prepare MiniVote for deployment"
```

Synchronize with GitHub:

```bash
git pull --rebase origin main
```

Push the changes:

```bash
git push origin main
```

GitHub now contains the latest application source code.

---

# 6. Deploy MiniVote to Render

Render provides cloud hosting for web applications.

For this workshop, MiniVote uses a Render Free Web Service and temporary SQLite storage.

### Step 1. Create a Render Account

Open:

https://render.com/

Sign in using your GitHub account.

### Step 2. Create a Web Service

Navigate to:

```text
Dashboard → New → Web Service
```

Connect the GitHub repository:

```text
priandoyo/minivote
```

Select the `main` branch.

### Step 3. Configure the Web Service

Use the following configuration:

| Setting | Value |
|---|---|
| Name | minivote |
| Runtime | Python 3 |
| Branch | main |
| Region | Singapore |
| Instance Type | Free |
| Build Command | `bash build.sh` |
| Start Command | `bash start.sh` |

### Step 4. Configure Environment Variables

Add the following environment variables:

| Key | Value |
|---|---|
| `SECRET_KEY` | Generated Django secret |
| `DEBUG` | `False` |

Generate a secret using Python:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Copy the generated value into the Render environment settings.

Do not commit production secrets to GitHub.

### Step 5. Deploy

Click:

```text
Create Web Service
```

Render will:

1. Clone the GitHub repository.
2. Install Python dependencies.
3. Collect static files.
4. Run database migrations during startup.
5. Start the Django application using Gunicorn.

### Step 6. Access the Application

Once deployment succeeds, open:

https://minivote.onrender.com

The application is now accessible through the internet.

### Step 7. Verify the Deployment

Test the application:

- Register a new user.
- Log in.
- Add candidates.
- Submit a vote.
- Verify voting results.
- Attempt to vote twice.

**Note:** The free Render service uses an ephemeral filesystem. SQLite data may be lost after redeployment, instance replacement, or other lifecycle events. This configuration is intended for temporary demonstrations and learning, not permanent election records.

---

# 7. Testing and Demonstration Scenario

The following scenario can be used during the workshop.

### Scenario: Faculty Student Election

Assume a faculty has 100 students and wants to select a student representative.

Three candidates participate:

- Candidate A
- Candidate B
- Candidate C

Each student registers and casts one vote.

Example voting results:

| Candidate | Votes | Percentage |
|---|---:|---:|
| Candidate A | 45 | 45% |
| Candidate B | 35 | 35% |
| Candidate C | 20 | 20% |
| **Total** | **100** | **100%** |

The application calculates the results and identifies Candidate A as the current winner.

### Suggested Test Cases

| Test | Expected Result |
|---|---|
| Register a new user | Account created |
| Register an existing username | Registration rejected |
| Login with correct password | Login successful |
| Login with incorrect password | Authentication rejected |
| Add a candidate | Candidate created |
| Add an existing candidate | Duplicate prevented |
| Vote for a candidate | Vote recorded |
| Vote for a second time | Duplicate vote rejected |
| View results | Updated vote counts displayed |
| View winner | Highest-vote candidate identified |

---

# 8. Scope and Limitations

MiniVote is intentionally designed as a simple community polling application.

### Included Scope

- User registration and authentication.
- Candidate management.
- Single-vote submission.
- Duplicate-vote prevention.
- Vote counting.
- Results visualization.
- Winner identification.

### Excluded Scope

- No dedicated administrator role within the voting application.
- No election scheduling or closing mechanism.
- No candidate approval process.
- No secret-ballot mechanism.
- No cryptographic verification of voting records.
- No advanced election auditing.
- No guarantee of persistent storage in the free hosting configuration.

### Security Considerations

Although Django provides password hashing, session management, CSRF protection, and database constraints, this project is not designed as a secure election platform.

In particular, the application does not provide cryptographic ballot secrecy, independent election verification, or a comprehensive tamper-evident audit trail.

It should be used for educational demonstrations and simple community polling, not official elections or high-stakes voting.

---

# 9. Learning Outcomes

After completing this workshop, participants should understand:

**Software Engineering**
- Web application architecture.
- Django project and application structure.
- URL routing and request handling.
- Model-View-Template concepts.
- CRUD operations.

**Database Engineering**
- Relational database concepts.
- Entity relationships.
- Primary keys and foreign keys.
- Database migrations.
- Database constraints.
- SQL-backed ORM operations.

**Application Security**
- User authentication.
- Password hashing.
- Session management.
- CSRF protection.
- Authorization.
- Duplicate transaction prevention.

**DevOps and Cloud Deployment**
- Git and GitHub.
- Cloud development environments.
- Dependency management.
- Environment variables.
- Application servers.
- Static file management.
- Cloud application deployment.

**Data Analytics and Visualization**
- Aggregation and counting.
- Voting statistics.
- Candidate rankings.
- Percentage calculations.
- Results visualization.

---

# 10. Technology Stack Summary

| Category | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Django 6.1 |
| Database | SQLite |
| Frontend | HTML, CSS, Bootstrap |
| Visualization | Chart.js |
| ORM | Django ORM |
| Authentication | Django Authentication |
| Development Environment | GitHub Codespaces |
| Version Control | Git and GitHub |
| Application Server | Gunicorn |
| Static Files | WhiteNoise |
| Cloud Hosting | Render |

---

# 11. Project Information

**Project:** MiniVote  
**Category:** Web Application Development  
**
