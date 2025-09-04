# Django Rate Limiting

A simple Django project demonstrating how to implement **rate limiting (throttling)** for API endpoints using Django REST Framework (DRF). This project shows how to apply both global and scoped rate limits to control how frequently clients can access certain views.

---

## Table of Contents

* [Medium Article](#medium-article)
* [Features](#features)
* [Tech Stack](#tech-stack)
* [Installation](#installation)
* [Configuration](#configuration)
* [API Endpoints](#api-endpoints)
* [Throttling Behavior](#throttling-behavior)
* [Testing the Rate Limits](#testing-the-rate-limits)
* [Folder Structure](#folder-structure)

---

## Medium Article

If you want a walkthrough of the codebase, you can refer to this medium article:
**[Django Snippet: Rate Limiting](https://medium.com/@kshitij2549/django-snippet-rate-limiting-604d0817a047)**

---

## Features

* Built with Django and Django REST Framework.
* Implements both:

  * `AnonRateThrottle`: for anonymous users.
  * `ScopedRateThrottle`: for endpoint-specific rate limits.
* Easily configurable via settings.
* Simple and clean project structure.

---

## Tech Stack

* **Python 3.10+**
* **Django 5.x**
* **Django REST Framework**

---

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/chickooooo/django-rate-limiting
   cd django-rate-limiting
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv env
   source env/bin/activate  # On Windows use: env\Scripts\activate
   ```

3. **Go to source folder**

   ```bash
   cd src
   ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

6. **Run the server**

   ```bash
   python manage.py runserver
   ```

---

## Configuration

In `src/settings.py`, the REST framework throttling is configured like this:

```py
REST_FRAMEWORK = {
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.ScopedRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "3/minute",
        "high_freq": "5/minute",
    },
}
```

* `anon`: Applies to all anonymous users globally.
* `high_freq`: A custom scope for specific views (used with `ScopedRateThrottle`).

---

## API Endpoints

| Endpoint        | View                   | Throttle Class       | Rate Limit   |
| --------------- | ---------------------- | -------------------- | ------------ |
| `/app1/common/` | `CommonThrottlingView` | `AnonRateThrottle`   | 3 per minute |
| `/app1/custom/` | `CustomThrottlingView` | `ScopedRateThrottle` | 5 per minute |

---

## Throttling Behavior

### `/app1/common/`

* Uses `AnonRateThrottle`.
* Applies to all anonymous users.
* After **3 requests per minute**, you'll receive a `429 Too Many Requests` error.

### `/app1/custom/`

* Uses `ScopedRateThrottle` with scope `"high_freq"`.
* Applies to anonymous (and authenticated if configured) users.
* Limit: **5 requests per minute**.

---

## Testing the Rate Limits

You can use `curl`, Postman, or your browser to test:

**Example using `curl`:**

```curl
curl -X GET http://localhost:8000/app1/common/
curl -X GET http://localhost:8000/app1/custom/
```

Repeat the request more than allowed (based on the configured limits) within a minute to trigger the throttle.

You should see a response like:

```json
{
    "detail": "Request was throttled. Expected available in 60 seconds."
}
```

---

## Folder Structure

```
django-rate-limiting/
├── src/
│   ├── app_one/
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── src/
│   │   ├── __init__.py
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── manage.py
│   └── requirements.txt
├── .gitignore
└── README.md
```
