# Local Link — Home Service Marketplace

A Django web application that connects homeowners with local service professionals. Built with Django, SQLite, and Tailwind CSS.

## Features

- **User Authentication**: Signup, login, logout with email verification
- **Role-Based Access**: Three user roles — Admin (Django admin), Professional, Homeowner
- **Service Booking**: Browse services, book professionals, track order status
- **CRUD Operations**: Create, Read, Update, and Delete (cancel) bookings
- **Pro Dashboard**: Professionals can accept jobs and update service status
- **Reviews System**: Customers can write and read service reviews
- **Email Notifications**: Booking confirmation and completion emails via Gmail SMTP
- **Search**: Search across all services
- **Responsive Design**: Mobile-friendly using Tailwind CSS

## Tech Stack

- Python 3.x
- Django 5.x
- SQLite (default database)
- Tailwind CSS (CDN)
- Vanilla JavaScript

## Project Structure

```
locallink/
├── manage.py
├── locallink/          # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/               # Main app
│   ├── models.py       # User, Service, SubService, Booking, Review
│   ├── views.py        # All views (FBV)
│   ├── urls.py
│   ├── admin.py
│   └── forms.py
├── templates/          # HTML templates
├── static/             # CSS, JS, images
└── requirements.txt
```

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd locallink
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (Admin)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the server**
   ```bash
   python manage.py runserver
   ```

7. **Open in browser**
   - Home: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Admin Credentials

- **Username**: admin
- **Password**: admin123
- **Admin Panel**: http://127.0.0.1:8000/admin/

## User Roles

| Role | Access |
|------|--------|
| Admin | Full control via Django admin panel — manage users, services, bookings |
| Professional | Pro Dashboard — accept jobs, update status, mark completion |
| Homeowner | Browse services, book services, write reviews, track orders |
