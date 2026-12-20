# E-Commerce Backend API (Django + DRF + SimpleJWT)

A full-featured e-commerce backend built with Django and Django REST Framework (DRF), featuring product management with image uploads, serializer-driven CRUD operations, server-rendered templates, and JWT authentication.

## Features
- **E-Commerce Models & Media Handling:** Structured Django models for products and categories (`store` app) with image upload support stored under `media/products/`.
- **RESTful API & CRUD Operations:** Full Create, Read, Update, and Delete functionality built with DRF serializers and views (`api` app).
- **JWT Authentication (`simple-jwt`):** Complete token lifecycle including registration, obtain token pair, refresh, verify, and blacklist (`user_auth` & `config`).
- **Protected Routes:** API endpoints secured with `IsAuthenticated` using `Authorization: Bearer <access_token>` headers, alongside `@login_required` session protection for standard Django HTML views.
- **Templates:** Basic HTML template views (`template/`).

## Tech Stack
- **Backend:** Python, Django, Django REST Framework
- **Auth:** `djangorestframework-simplejwt`
- **Database:** SQLite (development)
- **Media:** Django ImageField / `media/products/`

## Project Structure
```text
├── api/             # DRF serializers, API views, and routing
├── config/          # Project settings, root URLs, and JWT config
├── media/products/  # Uploaded product images
├── store/           # E-commerce models (Products, Categories) & views
├── template/        # HTML templates
├── user_auth/       # User authentication logic
└── manage.py
