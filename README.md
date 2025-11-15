# Travel Booking System

Simple Django travel booking application with MySQL database.

## Quick Setup

### 1. Create MySQL Database
```sql
CREATE DATABASE travel_db;
```

### 2. Update Password
Edit `travel_system/settings.py` line 78 - add your MySQL password

### 3. Install & Run
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### 4. Add Packages
- Go to http://127.0.0.1:8000/admin
- Login with superuser
- Add travel packages

## Features
✅ Browse travel packages
✅ User registration & login
✅ Book packages
✅ View bookings
✅ Admin panel
✅ MySQL database
✅ Clean UI

## Usage
1. Register/Login
2. Browse packages
3. Click "Book Now"
4. Fill booking form
5. View in "My Bookings"
