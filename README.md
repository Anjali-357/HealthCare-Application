# Healthcare Backend

A production-ready Django REST Framework backend for a Healthcare Management System with JWT authentication, PostgreSQL, and modular architecture.

## Tech Stack

- **Django** 4.2+ & **Django REST Framework**
- **PostgreSQL** database
- **JWT Authentication** (djangorestframework-simplejwt)
- **django-environ** for environment variables
- **django-cors-headers** for CORS

---

## Project Structure

```
healthcare_backend/
├── healthcare_backend/       # Main project
│   ├── settings.py          # PostgreSQL, JWT, CORS config
│   ├── urls.py              # API routing
│   └── ...
├── accounts/                # Authentication (custom user, register, login)
├── patients/                # Patient CRUD
├── doctors/                 # Doctor CRUD
├── mappings/                # Patient-Doctor assignments
├── manage.py
├── requirements.txt
└── .env.example
```

---

## Setup Instructions

### 1. Create Virtual Environment

```bash
cd "Healthcare Backend"
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Create a database:

```sql
CREATE DATABASE healthcare_db;
CREATE USER your_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO your_user;
```

### 4. Configure Environment Variables

Copy the example env file and edit:

```bash
cp .env.example .env
```

Edit `.env` with your values:

```
SECRET_KEY=your-super-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=healthcare_db
DB_USER=your_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

Use email as username when prompted.

### 7. Run Development Server

```bash
python manage.py runserver
```

API base URL: `http://127.0.0.1:8000/`

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register (name, email, password) |
| POST | `/api/auth/login/` | Login (email, password) → JWT |
| POST | `/api/auth/token/refresh/` | Refresh JWT access token |
| GET/PUT | `/api/auth/profile/` | Current user profile |
| GET/POST | `/api/patients/` | List/create patients |
| GET/PUT/DELETE | `/api/patients/<id>/` | Patient detail |
| GET/POST | `/api/doctors/` | List/create doctors |
| GET/PUT/DELETE | `/api/doctors/<id>/` | Doctor detail |
| GET/POST | `/api/mappings/` | List/create mappings |
| GET | `/api/mappings/patient/<patient_id>/` | Mappings for patient |
| DELETE | `/api/mappings/<id>/` | Remove mapping |

See `POSTMAN_GUIDE.md` for detailed testing instructions.

---

## Authentication

Protected endpoints require the JWT access token in the header:

```
Authorization: Bearer <access_token>
```

Obtain tokens via `/api/auth/register/` or `/api/auth/login/`.
