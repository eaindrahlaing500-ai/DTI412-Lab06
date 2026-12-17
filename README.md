# DTI412 Lab 06 – RESTful API with Django REST Framework

Smart Internship Management System — REST API layer built with Django REST Framework (DRF).

## Features
- `rest_framework` registered in `config/settings.py` (Session + Basic authentication)
- `InternshipRequestSerializer` (ModelSerializer) in `internships/serializers.py`
- Part 3 explicit `APIView` in `internships/views_apiview.py` (served at `/api/v0/internships/`)
- Part 4 Generic Views (`ListCreateAPIView`, `RetrieveUpdateDestroyAPIView`) in `internships/views.py`
- Extra credit:
  - **A** nested `student` object (`id`, `username`, `email`, `role`)
  - **B** `?status=APPROVED` filtering via `get_queryset()`
  - **C** `validate()` rejects `start_date >= end_date` with 400

## Endpoints
| Method | URL | Result |
|---|---|---|
| GET | `/api/v1/internships/` | 200 list |
| POST | `/api/v1/internships/` | 201 created (auth required) |
| GET | `/api/v1/internships/<id>/` | 200 detail / 404 |
| PUT / PATCH | `/api/v1/internships/<id>/` | 200 updated |
| DELETE | `/api/v1/internships/<id>/` | 204 No Content |

## Run locally
```powershell
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py shell < seed_dev_user.py   # creates dev user student1
python manage.py runserver
```
Open http://127.0.0.1:8000/api/v1/internships/ and log in via `/api-auth/login/`
(or use Basic Auth in Postman with the dev user from `seed_dev_user.py`).

Example POST body:
```json
{"company_name": "Agoda Services", "position": "Backend Developer Intern",
 "start_date": "2027-01-10", "end_date": "2027-05-30"}
```

Screenshots, logs (`docs/logs/`) and the lab report are in [`docs/`](docs/).
