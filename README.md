# Task Manager Pro API

Task Manager Pro API is a multi-tenant SaaS-style backend system built with **Django REST Framework** and **PostgreSQL**.

It is designed for companies and teams to manage workspaces, projects, tasks, team members, comments, and activity logs through a secure REST API.

This project demonstrates real-world backend development concepts including JWT authentication, role-based access control, relational database design, workspace-level data isolation, API filtering, searching, ordering, pagination, activity tracking, Swagger documentation, and Django admin management.

---

## Repository Description

A multi-tenant SaaS task management backend built with Django REST Framework and PostgreSQL, featuring JWT authentication, role-based access control, workspaces, projects, tasks, comments, activity logs, filtering, Swagger docs, and admin management.

---

## Project Overview

In a company, multiple teams work on different projects. Each project contains tasks that may be assigned to team members. Team members need to track progress, update task statuses, add comments, and keep a history of important actions.

Task Manager Pro API solves this problem by providing a backend system where:

- A user can register and log in.
- A user can create a workspace.
- A workspace represents a company or team.
- Workspace owners can add members.
- Members can have different roles.
- Projects can be created inside workspaces.
- Tasks can be created inside projects.
- Tasks can be assigned to workspace members.
- Users can comment on tasks.
- Important actions are automatically recorded in activity logs.
- APIs are protected using JWT authentication.
- Users can only access data from workspaces where they are members.

---

## Key Features

- User registration
- User login
- JWT authentication using SimpleJWT
- Authenticated user profile endpoint
- Workspace management
- Workspace member management
- Role-based access control
- Multi-tenant workspace data isolation
- Project management
- Task creation and assignment
- Task status tracking
- Task priority management
- Task due dates
- My assigned tasks endpoint
- Task comments
- Activity logs for important system actions
- Filtering, searching, and ordering
- Pagination
- Swagger API documentation
- Redoc API documentation
- Django admin panel configuration
- Environment-based settings using `.env`
- PostgreSQL database integration
- Clean modular Django app structure

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django | Web framework |
| Django REST Framework | REST API development |
| PostgreSQL | Relational database |
| SimpleJWT | JWT authentication |
| django-filter | Filtering API data |
| drf-spectacular | Swagger and Redoc API documentation |
| python-decouple | Environment variable management |

---

## System Roles

The system supports four workspace roles.

| Role | Description |
|---|---|
| Owner | Full control over workspace, members, projects, tasks, comments, and logs |
| Admin | Can manage workspace members, projects, and tasks |
| Manager | Can create and manage projects and tasks |
| Member | Can view workspace data, update assigned task status, and comment on tasks |

---

## Core Modules

```text
Task Manager Pro API
│
├── Accounts
│   ├── Register
│   ├── Login
│   ├── JWT token refresh
│   └── User profile
│
├── Workspaces
│   ├── Create workspace
│   ├── List workspaces
│   ├── Update workspace
│   └── Delete workspace
│
├── Workspace Members
│   ├── Add members
│   ├── Assign roles
│   └── List members
│
├── Projects
│   ├── Create projects
│   ├── List workspace projects
│   ├── Update projects
│   └── Delete projects
│
├── Tasks
│   ├── Create tasks
│   ├── Assign tasks
│   ├── Update task status
│   ├── Set priority
│   ├── Set due date
│   ├── Filter tasks
│   ├── Search tasks
│   └── View assigned tasks
│
├── Comments
│   ├── Add task comments
│   ├── Update own comments
│   └── Delete comments
│
└── Activity Logs
    ├── Workspace logs
    ├── Project logs
    └── Task logs
```

---

## Database Design

Main database models:

```text
User
│
├── Workspace
│   ├── name
│   ├── description
│   ├── owner
│   ├── created_at
│   └── updated_at
│
├── WorkspaceMember
│   ├── workspace
│   ├── user
│   ├── role
│   └── joined_at
│
├── Project
│   ├── workspace
│   ├── name
│   ├── description
│   ├── status
│   ├── start_date
│   ├── end_date
│   ├── created_by
│   ├── created_at
│   └── updated_at
│
├── Task
│   ├── project
│   ├── title
│   ├── description
│   ├── assigned_to
│   ├── created_by
│   ├── status
│   ├── priority
│   ├── due_date
│   ├── created_at
│   └── updated_at
│
├── Comment
│   ├── task
│   ├── user
│   ├── message
│   ├── created_at
│   └── updated_at
│
└── ActivityLog
    ├── workspace
    ├── project
    ├── task
    ├── user
    ├── action
    └── created_at
```

---

## Project Structure

```text
task-manager-pro-api/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── accounts/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── workspaces/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   ├── utils.py
│   └── views.py
│
├── projects/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── tasks/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── comments/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
└── activity_logs/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── serializers.py
    ├── services.py
    ├── urls.py
    └── views.py
```

---

## Requirements

```txt
Django>=5.0,<6.0
djangorestframework
djangorestframework-simplejwt
psycopg2-binary
python-decouple
django-filter
drf-spectacular
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/task-manager-pro-api.git
cd task-manager-pro-api
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate Virtual Environment

For Linux/macOS:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory.

You can copy the example file:

```bash
cp .env.example .env
```

Example `.env`:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DATABASE_NAME=task_manager_db
DATABASE_USER=task_manager_user
DATABASE_PASSWORD=yourpassword
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

Important:

```text
Never push your real .env file to GitHub.
```

---

## PostgreSQL Setup

Login to PostgreSQL:

```bash
sudo -u postgres psql
```

Create database and user:

```sql
CREATE DATABASE task_manager_db;
CREATE USER task_manager_user WITH PASSWORD 'yourpassword';
ALTER ROLE task_manager_user SET client_encoding TO 'utf8';
ALTER ROLE task_manager_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE task_manager_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE task_manager_db TO task_manager_user;
\q
```

For PostgreSQL 15 or above, also run:

```bash
sudo -u postgres psql -d task_manager_db
```

Then run:

```sql
GRANT ALL ON SCHEMA public TO task_manager_user;
\q
```

---

## Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Create Superuser

```bash
python manage.py createsuperuser
```

---

## Run Development Server

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

---

## API Documentation

Swagger documentation:

```text
http://127.0.0.1:8000/api/docs/
```

Redoc documentation:

```text
http://127.0.0.1:8000/api/redoc/
```

OpenAPI schema:

```text
http://127.0.0.1:8000/api/schema/
```

---

## Authentication

This project uses JWT authentication.

After logging in, the API returns an access token and refresh token.

Example response:

```json
{
  "refresh": "your_refresh_token",
  "access": "your_access_token"
}
```

Use the access token in protected API requests:

```text
Authorization: Bearer your_access_token
```

---

## API Endpoints

### Accounts

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| POST | `/api/accounts/register/` | Register new user | No |
| POST | `/api/accounts/login/` | Login user and get JWT tokens | No |
| POST | `/api/accounts/token/refresh/` | Refresh access token | No |
| GET | `/api/accounts/me/` | Get logged-in user profile | Yes |

---

### Workspaces

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| GET | `/api/workspaces/` | List user workspaces | Yes |
| POST | `/api/workspaces/` | Create workspace | Yes |
| GET | `/api/workspaces/{id}/` | Get workspace detail | Yes |
| PATCH | `/api/workspaces/{id}/` | Update workspace | Yes |
| DELETE | `/api/workspaces/{id}/` | Delete workspace | Yes |

---

### Workspace Members

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| GET | `/api/workspaces/{id}/members/` | List workspace members | Yes |
| POST | `/api/workspaces/{id}/members/` | Add member to workspace | Yes |

---

### Projects

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| GET | `/api/workspaces/{workspace_id}/projects/` | List projects in a workspace | Yes |
| POST | `/api/workspaces/{workspace_id}/projects/` | Create project in a workspace | Yes |
| GET | `/api/projects/{project_id}/` | Get project detail | Yes |
| PATCH | `/api/projects/{project_id}/` | Update project | Yes |
| DELETE | `/api/projects/{project_id}/` | Delete project | Yes |

---

### Tasks

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| GET | `/api/projects/{project_id}/tasks/` | List project tasks | Yes |
| POST | `/api/projects/{project_id}/tasks/` | Create task in a project | Yes |
| GET | `/api/tasks/my/` | List tasks assigned to logged-in user | Yes |
| GET | `/api/tasks/{task_id}/` | Get task detail | Yes |
| PATCH | `/api/tasks/{task_id}/` | Update task | Yes |
| DELETE | `/api/tasks/{task_id}/` | Delete task | Yes |

---

### Comments

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| GET | `/api/tasks/{task_id}/comments/` | List comments for a task | Yes |
| POST | `/api/tasks/{task_id}/comments/` | Add comment to a task | Yes |
| GET | `/api/comments/{comment_id}/` | Get comment detail | Yes |
| PATCH | `/api/comments/{comment_id}/` | Update comment | Yes |
| DELETE | `/api/comments/{comment_id}/` | Delete comment | Yes |

---

### Activity Logs

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| GET | `/api/workspaces/{workspace_id}/activity-logs/` | List workspace activity logs | Yes |
| GET | `/api/projects/{project_id}/activity-logs/` | List project activity logs | Yes |
| GET | `/api/tasks/{task_id}/activity-logs/` | List task activity logs | Yes |

---

## Filtering, Searching, and Ordering

Task APIs support filtering, searching, and ordering.

### Filter Tasks by Status

```text
GET /api/projects/1/tasks/?status=todo
```

### Filter Tasks by Priority

```text
GET /api/projects/1/tasks/?priority=high
```

### Filter Tasks by Assigned User

```text
GET /api/projects/1/tasks/?assigned_to=2
```

### Filter Tasks by Due Date

```text
GET /api/projects/1/tasks/?due_date=2026-06-01
```

### Search Tasks

```text
GET /api/projects/1/tasks/?search=login
```

### Order Tasks by Due Date

```text
GET /api/projects/1/tasks/?ordering=due_date
```

### Order Tasks by Latest Created

```text
GET /api/projects/1/tasks/?ordering=-created_at
```

---

## Example API Testing Flow

### 1. Register Owner User

```http
POST /api/accounts/register/
```

Request body:

```json
{
  "username": "owner",
  "email": "owner@example.com",
  "first_name": "Owner",
  "last_name": "User",
  "password": "StrongPass123"
}
```

---

### 2. Login

```http
POST /api/accounts/login/
```

Request body:

```json
{
  "username": "owner",
  "password": "StrongPass123"
}
```

Example response:

```json
{
  "refresh": "refresh_token_here",
  "access": "access_token_here"
}
```

Use the access token in the Authorization header:

```text
Authorization: Bearer access_token_here
```

---

### 3. Create Workspace

```http
POST /api/workspaces/
```

Request body:

```json
{
  "name": "Acme Software House",
  "description": "Company workspace for managing projects and tasks."
}
```

---

### 4. Register Manager User

```http
POST /api/accounts/register/
```

Request body:

```json
{
  "username": "manager",
  "email": "manager@example.com",
  "first_name": "Manager",
  "last_name": "User",
  "password": "StrongPass123"
}
```

---

### 5. Add Manager to Workspace

```http
POST /api/workspaces/1/members/
```

Request body:

```json
{
  "user_id": 2,
  "role": "manager"
}
```

---

### 6. Create Project

```http
POST /api/workspaces/1/projects/
```

Request body:

```json
{
  "name": "Website Redesign",
  "description": "Redesign the company website.",
  "status": "active",
  "start_date": "2026-06-01",
  "end_date": "2026-06-30"
}
```

---

### 7. Create Task

```http
POST /api/projects/1/tasks/
```

Request body:

```json
{
  "title": "Create login API",
  "description": "Build JWT login endpoint.",
  "assigned_to": 2,
  "status": "todo",
  "priority": "high",
  "due_date": "2026-06-10"
}
```

---

### 8. View My Assigned Tasks

```http
GET /api/tasks/my/
```

---

### 9. Update Task Status

```http
PATCH /api/tasks/1/
```

Request body:

```json
{
  "status": "in_progress"
}
```

---

### 10. Add Task Comment

```http
POST /api/tasks/1/comments/
```

Request body:

```json
{
  "message": "I have started working on this task."
}
```

---

### 11. View Task Activity Logs

```http
GET /api/tasks/1/activity-logs/
```

---

## Permission Rules

### Workspace Permissions

| Action | Owner | Admin | Manager | Member |
|---|---|---|---|---|
| View workspace | Yes | Yes | Yes | Yes |
| Update workspace | Yes | Yes | No | No |
| Delete workspace | Yes | No | No | No |
| Add members | Yes | Yes | No | No |
| View members | Yes | Yes | Yes | Yes |

---

### Project Permissions

| Action | Owner | Admin | Manager | Member |
|---|---|---|---|---|
| View projects | Yes | Yes | Yes | Yes |
| Create projects | Yes | Yes | Yes | No |
| Update projects | Yes | Yes | Yes | No |
| Delete projects | Yes | Yes | No | No |

---

### Task Permissions

| Action | Owner | Admin | Manager | Member |
|---|---|---|---|---|
| View tasks | Yes | Yes | Yes | Yes |
| Create tasks | Yes | Yes | Yes | No |
| Update full task | Yes | Yes | Yes | No |
| Update assigned task status | Yes | Yes | Yes | Yes |
| Delete task | Yes | Yes | Yes | No |

---

### Comment Permissions

| Action | Owner | Admin | Manager | Member |
|---|---|---|---|---|
| View comments | Yes | Yes | Yes | Yes |
| Add comments | Yes | Yes | Yes | Yes |
| Update own comment | Yes | Yes | Yes | Yes |
| Delete own comment | Yes | Yes | Yes | Yes |
| Delete any comment | Yes | Yes | No | No |

---

## Activity Log Events

The system automatically creates activity logs for important actions.

Examples:

- Workspace created
- Member added to workspace
- Project created
- Project status changed
- Task created
- Task assigned
- Task status changed
- Task priority changed
- Task due date changed
- Task reassigned
- Comment added to task

Activity logs are read-only from the API.

Users cannot manually create fake logs. Logs are generated by backend actions.

---

## Security Features

- JWT-based authentication
- Protected API endpoints
- Role-based access control
- Workspace-level data isolation
- Environment variables for secrets
- `.env` excluded from Git
- Validation for task assignment
- Validation for project dates
- Validation for task due dates
- Permission checks before update and delete operations
- Users cannot access workspaces where they are not members
- Users cannot assign tasks to people outside the workspace

---

## Performance Improvements

The project uses query optimization techniques such as:

- `select_related()` for foreign key relationships
- `prefetch_related()` for related objects
- Pagination for list APIs
- Separate read and write serializers
- Filtering and searching to reduce unnecessary data loading
- Structured API responses for better frontend integration

---

## Django Admin Panel

The Django admin panel supports management of:

- Workspaces
- Workspace members
- Projects
- Tasks
- Comments
- Activity logs

Admin URL:

```text
http://127.0.0.1:8000/admin/
```

---

## Common Commands

### Run Development Server

```bash
python manage.py runserver
```

### Make Migrations

```bash
python manage.py makemigrations
```

### Apply Migrations

```bash
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Run Django Checks

```bash
python manage.py check
```

### Collect Static Files

```bash
python manage.py collectstatic
```

---

## Manual Testing Checklist

Use this checklist to verify the project.

### Authentication

- Register a new user
- Login with username and password
- Get access and refresh tokens
- Access protected endpoint using JWT token
- Get logged-in user profile

### Workspace

- Create workspace
- List user workspaces
- Update workspace as owner/admin
- Try updating workspace as member
- Delete workspace as owner
- Try deleting workspace as non-owner

### Members

- Add member to workspace
- Assign member role
- List workspace members
- Try adding same user twice
- Try adding member as manager/member

### Projects

- Create project as owner/admin/manager
- List workspace projects
- Update project
- Delete project as owner/admin
- Try deleting project as manager/member

### Tasks

- Create task
- Assign task to workspace member
- Try assigning task to non-workspace member
- Update task status
- Update task priority
- Update task due date
- View my assigned tasks
- Filter tasks by status
- Filter tasks by priority
- Search tasks by title
- Order tasks by due date

### Comments

- Add comment to task
- List task comments
- Update own comment
- Try updating another user's comment
- Delete own comment
- Delete any comment as owner/admin

### Activity Logs

- Confirm log after workspace creation
- Confirm log after member added
- Confirm log after project created
- Confirm log after task created
- Confirm log after task status changed
- Confirm log after comment added

---

## Future Improvements

Planned improvements:

- Automated API tests
- Docker setup
- Docker Compose setup
- Production deployment configuration
- Postman collection
- CI/CD pipeline
- Email invitation system
- Password reset flow
- Task labels
- Task attachments
- Notification system
- Dashboard analytics endpoint
- Team performance reports
- Soft delete for projects and tasks
- Audit logs with old and new values

---

## What I Learned

While building this project, I practiced and improved:

- Django project structure
- Django REST Framework APIs
- JWT authentication
- PostgreSQL database design
- One-to-many relationships
- Role-based access control
- Multi-tenant data isolation
- Serializer validation
- Nested API routes
- API filtering
- API searching
- API ordering
- Pagination
- Query optimization
- Swagger documentation
- Django admin customization
- Clean backend project organization
- Writing backend logic without depending fully on AI-generated code

---

## Resume Project Description

**Task Manager Pro — SaaS Backend System**

- Built a multi-tenant task management backend using Django REST Framework and PostgreSQL for managing company workspaces, projects, tasks, comments, and activity logs.
- Implemented JWT authentication and role-based access control with Owner, Admin, Manager, and Member permissions.
- Designed relational database models for workspaces, members, projects, tasks, comments, and system activity tracking.
- Developed REST APIs for project management, task assignment, status tracking, priorities, due dates, comments, filtering, searching, and ordering.
- Added activity logging to track key user actions including task creation, assignment, status updates, priority changes, and comments.
- Optimized API performance using select_related, prefetch_related, pagination, and structured serializers.
- Added Swagger API documentation, Django admin configuration, environment-based settings, and PostgreSQL integration.

---

## Interview Explanation

Task Manager Pro API is a SaaS-style backend system built with Django REST Framework and PostgreSQL.

The idea is that a company can create a workspace, add members with different roles, create projects, assign tasks, track task progress, add comments, and view activity logs.

I implemented JWT authentication, role-based permissions, relational database models, REST APIs, filtering, searching, pagination, Swagger documentation, and Django admin configuration.

The most challenging part was handling permissions because users should only access data from workspaces where they are members. I solved this by checking workspace membership and user roles before allowing access to projects, tasks, comments, and logs.

---

## GitHub Topics

Recommended repository topics:

```text
django
django-rest-framework
postgresql
backend
rest-api
jwt-authentication
simplejwt
task-management
saas
role-based-access-control
rbac
swagger
drf-spectacular
python
portfolio-project
```

---

## Author

**Shakeeb Ur Rehman**

Backend Developer focused on Python, Django, Django REST Framework, PostgreSQL, and scalable REST API development.

---

## License

This project is open-source and available under the MIT License.

