# CSB-Polls

The application is based on the Django's starter template Polls and there is also added registration, login and search possibility.
This application demonstrates 5 security vulnerabilities.

Installation instructions:

Clone the repository: https://github.com/F4U57O/csb-polls

Go to the root where is manage.py

```
python –m venv .venv
```

```
source .venv/bin/activate
```

```
pip install "django>=5.1"
```

```
python manage.py migrate
```

```
python manage.py createsuperuser
```

```
python manage.py runserver
```
