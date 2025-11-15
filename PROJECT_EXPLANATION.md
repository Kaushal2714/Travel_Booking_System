# 📚 Django Travel Booking System - Complete Explanation

## 🎯 Project Overview
This is a web application where users can browse travel packages, register accounts, login, and book trips. All data is stored in MySQL database.

---

## 📁 Project Structure Explained

```
travel_system/              # Main project folder (settings & configuration)
├── settings.py            # All project settings (database, apps, etc.)
├── urls.py                # Main URL routing (connects URLs to views)
└── wsgi.py                # Web server gateway (for deployment)

booking/                   # Main application folder (business logic)
├── models.py             # Database tables definition
├── views.py              # Functions that handle requests
├── urls.py               # URL patterns for booking app
├── admin.py              # Admin panel configuration
└── forms.py              # (Not used - we use Django's built-in forms)

templates/                # HTML files (what users see)
├── base.html            # Main template (navbar, footer, common design)
├── home.html            # Homepage with all packages
├── package_detail.html  # Single package details page
├── book.html            # Booking form page
├── my_bookings.html     # User's booking history
├── login.html           # Login page
└── register.html        # Registration page

media/                    # Folder for uploaded images
manage.py                 # Django command-line tool
requirements.txt          # List of Python packages needed
```

---

## 🗄️ Database (MySQL) - models.py

### What is a Model?
A model is a Python class that represents a database table.

### Package Model (Travel Packages)
```python
class Package(models.Model):
    name = models.CharField(max_length=200)           # Package name (e.g., "Bali Paradise")
    destination = models.CharField(max_length=200)    # Where (e.g., "Bali, Indonesia")
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price (e.g., 1299.00)
    days = models.IntegerField()                      # Duration (e.g., 7 days)
    description = models.TextField()                  # Full description
    image = models.ImageField(upload_to='packages/', blank=True)  # Optional image
```

**Why?** This creates a table in MySQL to store all travel packages.

### Booking Model (User Bookings)
```python
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)      # Who booked
    package = models.ForeignKey(Package, on_delete=models.CASCADE) # Which package
    name = models.CharField(max_length=100)           # Customer name
    email = models.EmailField()                       # Customer email
    phone = models.CharField(max_length=15)           # Customer phone
    date = models.DateField()                         # Travel date
    persons = models.IntegerField(default=1)          # Number of people
    total_price = models.DecimalField(max_digits=10, decimal_places=2)  # Total cost
    created_at = models.DateTimeField(auto_now_add=True)  # When booked
```

**Why?** This stores all bookings made by users.

---

## 🎮 Views (views.py) - The Brain

Views are Python functions that:
1. Receive user requests
2. Process data
3. Return HTML pages

### 1. Home View
```python
def home(request):
    packages = Package.objects.all()  # Get all packages from database
    return render(request, 'home.html', {'packages': packages})
```
**What it does:** Shows all travel packages on homepage.

### 2. Package Detail View
```python
def package_detail(request, pk):
    package = get_object_or_404(Package, pk=pk)  # Get one package by ID
    return render(request, 'package_detail.html', {'package': package})
```
**What it does:** Shows details of one specific package.

### 3. Book Package View
```python
@login_required  # User must be logged in
def book_package(request, pk):
    package = get_object_or_404(Package, pk=pk)
    if request.method == 'POST':  # If form submitted
        # Get form data
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        date = request.POST['date']
        persons = int(request.POST['persons'])
        total = package.price * persons  # Calculate total
        
        # Save to database
        Booking.objects.create(
            user=request.user,
            package=package,
            name=name,
            email=email,
            phone=phone,
            date=date,
            persons=persons,
            total_price=total
        )
        messages.success(request, 'Booking successful!')
        return redirect('my_bookings')
    return render(request, 'book.html', {'package': package})
```
**What it does:** 
- Shows booking form
- When submitted, saves booking to database
- Calculates total price automatically

### 4. My Bookings View
```python
@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_bookings.html', {'bookings': bookings})
```
**What it does:** Shows all bookings made by logged-in user.

### 5. Register View
```python
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)  # Django's built-in form
        if form.is_valid():
            user = form.save()  # Create user in database
            login(request, user)  # Log them in automatically
            messages.success(request, 'Account created!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
```
**What it does:** Creates new user account.

### 6. Login View
```python
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)  # Log user in
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})
```
**What it does:** Logs user in if credentials are correct.

---

## 🛣️ URLs (urls.py) - The Router

URLs connect web addresses to views.

### Main URLs (travel_system/urls.py)
```python
urlpatterns = [
    path('admin/', admin.site.urls),      # Admin panel
    path('', include('booking.urls')),    # Include booking app URLs
]
```

### Booking URLs (booking/urls.py)
```python
urlpatterns = [
    path('', views.home, name='home'),                          # Homepage
    path('package/<int:pk>/', views.package_detail, name='package_detail'),  # Package details
    path('book/<int:pk>/', views.book_package, name='book_package'),  # Booking form
    path('my-bookings/', views.my_bookings, name='my_bookings'),  # User bookings
    path('register/', views.register, name='register'),          # Register
    path('login/', views.user_login, name='login'),             # Login
    path('logout/', views.user_logout, name='logout'),          # Logout
]
```

**Example:**
- User visits: `http://127.0.0.1:8000/package/1/`
- Django calls: `package_detail(request, pk=1)`
- Returns: Package details page

---

## 🎨 Templates (HTML) - The Face

Templates are HTML files with Django template language.

### Base Template (base.html)
```html
<!DOCTYPE html>
<html>
<head>
    <title>Travel Booking</title>
    <style>/* CSS styles */</style>
</head>
<body>
    <nav><!-- Navigation bar --></nav>
    
    {% if messages %}
        <!-- Show success/error messages -->
    {% endif %}
    
    {% block content %}
        <!-- Child templates insert content here -->
    {% endblock %}
</body>
</html>
```
**Why?** Avoid repeating navbar/footer on every page.

### Home Template (home.html)
```html
{% extends 'base.html' %}  <!-- Use base template -->

{% block content %}
    <h1>Discover Amazing Destinations</h1>
    
    {% for package in packages %}  <!-- Loop through packages -->
        <div class="card">
            <img src="...">
            <h3>{{ package.name }}</h3>
            <p>{{ package.destination }}</p>
            <p>${{ package.price }}</p>
            <a href="{% url 'package_detail' package.id %}">View Details</a>
        </div>
    {% endfor %}
{% endblock %}
```

**Django Template Tags:**
- `{% for %}` - Loop through items
- `{{ variable }}` - Display variable
- `{% if %}` - Conditional logic
- `{% url 'name' %}` - Generate URL

---

## ⚙️ Settings (settings.py)

### Database Configuration
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',  # Use MySQL
        'NAME': 'travel_booking',              # Database name
        'USER': 'root',                        # MySQL username
        'PASSWORD': 'Kaushal@123',             # MySQL password
        'HOST': 'localhost',                   # MySQL server
        'PORT': '3306',                        # MySQL port
    }
}
```

### Installed Apps
```python
INSTALLED_APPS = [
    'django.contrib.admin',      # Admin panel
    'django.contrib.auth',       # User authentication
    'django.contrib.contenttypes',
    'django.contrib.sessions',   # User sessions
    'django.contrib.messages',   # Flash messages
    'django.contrib.staticfiles', # CSS, JS files
    'booking',                   # Our app
]
```

### Templates Configuration
```python
TEMPLATES = [
    {
        'DIRS': [BASE_DIR / 'templates'],  # Where to find templates
        'APP_DIRS': True,                  # Look in app folders too
    },
]
```

---

## 🔐 Admin Panel (admin.py)

```python
@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ['name', 'destination', 'price', 'days']  # Columns to show
```

**Why?** Allows admin to add/edit packages without coding.

**Access:** `http://127.0.0.1:8000/admin`

---

## 🔄 How It All Works Together

### Example: User Books a Package

1. **User clicks "Book Now"**
   - URL: `/book/1/`
   - Django calls: `book_package(request, pk=1)`

2. **View gets package from database**
   ```python
   package = Package.objects.get(pk=1)  # Get Bali package
   ```

3. **View renders booking form**
   ```python
   return render(request, 'book.html', {'package': package})
   ```

4. **User fills form and submits**
   - Form data sent via POST request

5. **View saves booking to database**
   ```python
   Booking.objects.create(
       user=request.user,
       package=package,
       name="John Doe",
       email="john@example.com",
       # ... other fields
   )
   ```

6. **MySQL stores the data**
   - New row added to `booking_booking` table

7. **User redirected to "My Bookings"**
   ```python
   return redirect('my_bookings')
   ```

---

## 🗃️ MySQL Database Tables

### auth_user (Django's built-in)
Stores user accounts (username, password, email)

### booking_package
```
+----+-----------------+-----------------+---------+------+
| id | name            | destination     | price   | days |
+----+-----------------+-----------------+---------+------+
|  1 | Bali Paradise   | Bali, Indonesia | 1299.00 |    7 |
|  2 | Paris Romance   | Paris, France   | 1899.00 |    5 |
+----+-----------------+-----------------+---------+------+
```

### booking_booking
```
+----+---------+------------+-------------+-------+---------+-------------+
| id | user_id | package_id | name        | date  | persons | total_price |
+----+---------+------------+-------------+-------+---------+-------------+
|  1 |       1 |          1 | John Doe    | 2025-12-01 | 2  | 2598.00    |
+----+---------+------------+-------------+-------+---------+-------------+
```

---

## 🎨 CSS Styling

All CSS is in `<style>` tags in `base.html`:

```css
.card {
    background: white;
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.btn {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 12px 30px;
    border-radius: 25px;
}
```

**Why inline CSS?** Simpler for small projects. For larger projects, use separate CSS files.

---

## 🔑 Key Django Concepts

### 1. MVT Pattern (Model-View-Template)
- **Model:** Database structure (models.py)
- **View:** Business logic (views.py)
- **Template:** HTML presentation (templates/)

### 2. ORM (Object-Relational Mapping)
Instead of writing SQL:
```sql
SELECT * FROM booking_package WHERE id = 1;
```

You write Python:
```python
Package.objects.get(id=1)
```

### 3. Migrations
Convert Python models to database tables:
```bash
python manage.py makemigrations  # Create migration files
python manage.py migrate         # Apply to database
```

### 4. Authentication
Django handles:
- Password hashing (security)
- Login/logout
- User sessions
- Permission checking

### 5. CSRF Protection
```html
{% csrf_token %}
```
Prevents malicious form submissions.

---

## 📦 Dependencies (requirements.txt)

```
Django==5.2.5          # Web framework
mysqlclient==2.2.4     # MySQL database connector
Pillow==11.0.0         # Image handling
```

---

## 🚀 Common Commands

```bash
# Start development server
python manage.py runserver

# Create database tables
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Open Python shell with Django
python manage.py shell

# Check for errors
python manage.py check
```

---

## 🎯 Summary

1. **User visits website** → Django receives request
2. **URLs.py routes** → Calls appropriate view function
3. **View processes** → Gets data from database (models)
4. **Template renders** → HTML with data inserted
5. **User sees page** → Beautiful UI with travel packages
6. **User books** → Data saved to MySQL database

**Everything is connected:**
- Models ↔ Database
- Views ↔ Models
- Templates ↔ Views
- URLs ↔ Views

This is the complete Django workflow! 🎉
