"""Create a local development user for testing the API (Basic Auth in Postman).

Run:  python manage.py shell < seed_dev_user.py
Dev-only credentials -- never use on a real deployment.
"""
from django.contrib.auth import get_user_model

User = get_user_model()
USERNAME, PASSWORD = 'student1', 'lab06-dev-pass'
user, created = User.objects.get_or_create(
    username=USERNAME, defaults={'email': 'student1@example.com', 'role': 'STUDENT'}
)
user.set_password(PASSWORD)
user.save()
print(('Created' if created else 'Updated'), 'dev user', USERNAME)
