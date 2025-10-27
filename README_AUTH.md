# 🔐 Authentication System - Setup Guide

## Overview
This project uses a custom user model (`CustomUser`) with email-based authentication. The system is basic but powerful with essential features:

- ✅ Email-based login (no username required)
- ✅ Secure password hashing (Django's default)
- ✅ Password validation (uppercase, number, special character)
- ✅ Session-based authentication
- ✅ Protected routes via `@login_required` decorator
- ✅ Admin panel integration

## 🚀 Quick Setup

### 1. Reset Database (First Time Only)
If you're starting fresh or changing the user model:

```bash
python setup_auth.py
```

This will:
- Delete old database
- Create fresh migrations
- Apply all migrations
- Set up CustomUser model

### 2. Create Superuser
Create an admin account to access the admin panel:

```bash
python manage.py createsuperuser
```

You'll be prompted for:
- Email: your@email.com
- Full Name: Your Name
- Password: (must contain uppercase, number, and special character)

### 3. Run Server
```bash
python manage.py runserver
```

### 4. Access Application
- **Login Page**: http://127.0.0.1:8000/login_signup/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Dashboard**: http://127.0.0.1:8000/dashboard/ (requires login)

## 📋 Features

### Authentication Flow

#### Sign Up
1. User visits `/login_signup/`
2. Clicks "Sign Up" tab
3. Enters full name, email, and password
4. Password validated (uppercase, number, special character)
5. Account created in database
6. User redirected to login

#### Login
1. User enters email and password
2. Backend validates credentials
3. Creates user session
4. Redirects to `/dashboard/`

#### Logout
- Calls Django's `logout()` function
- Destroys user session
- Redirects to login page

### Protected Routes
All these routes require authentication:
- `/dashboard/` - Lab dashboard
- `/create_lab/` - Create new lab
- `/edit_lab/` - Edit existing lab
- `/view_lab/` - View lab details
- `/download_data/` - Download lab data

Unauthenticated users are redirected to `/login_signup/`.

## 🔧 Configuration

### Settings (`labInventory/settings.py`)
```python
AUTH_USER_MODEL = 'compmangement.CustomUser'
LOGIN_URL = '/login_signup/'
LOGIN_REDIRECT_URL = '/dashboard/'
LOGOUT_REDIRECT_URL = '/login_signup/'
```

### URLs (`compmangement/urls.py`)
- `/login/` - POST login credentials
- `/signup/` - POST signup data
- `/logout/` - GET logout user
- `/forgot_password/` - Password reset

### Views (`compmangement/views.py`)
- `login_view()` - Handles login POST
- `signup_view()` - Handles signup POST
- `logout_view()` - Handles logout

## 📊 User Model

### CustomUser Fields
```python
email = EmailField(unique=True)  # Login identifier
full_name = CharField(max_length=100)
is_active = BooleanField(default=True)
is_staff = BooleanField(default=False)
is_superuser = BooleanField(default=False)
date_joined = DateTimeField(auto_now_add=True)
```

### Password Requirements
- ✅ At least one uppercase letter
- ✅ At least one number
- ✅ At least one special character (!@#$%^&*(),.?":{}|<>)

## 🧪 Testing

### Test Login
1. Go to http://127.0.0.1:8000/login_signup/
2. Use your superuser credentials
3. Should redirect to `/dashboard/`

### Test Signup
1. Go to http://127.0.0.1:8000/login_signup/
2. Click "Sign Up" tab
3. Fill in form with valid password
4. Should create account and switch to login

### Test Protected Route
1. Logout from `/logout/`
2. Try accessing `/dashboard/`
3. Should redirect to `/login_signup/`

## 🐛 Troubleshooting

### "AUTH_USER_MODEL settings changes"
**Error**: Custom user model was changed after initial migration  
**Solution**: Run `python setup_auth.py` to reset database

### "Email already exists"
**Error**: Trying to signup with existing email  
**Solution**: Use a different email or login instead

### "Password requirements not met"
**Error**: Password doesn't meet validation rules  
**Solution**: Use password with uppercase, number, and special character

### "CSRF token missing or incorrect"
**Error**: Django CSRF protection  
**Solution**: Use `@csrf_exempt` decorator on API views (already applied)

### "No module named 'compmangement.models'"
**Error**: Import error  
**Solution**: Make sure you're in the project root directory

## 📝 API Endpoints

### Login (`POST /login/`)
```javascript
fetch('/login/', {
    method: 'POST',
    body: new FormData(loginForm)
})
.then(response => response.json())
.then(data => {
    if (data.success) {
        window.location.href = data.redirect;
    }
});
```

### Signup (`POST /signup/`)
```javascript
fetch('/signup/', {
    method: 'POST',
    body: new FormData(signupForm)
})
.then(response => response.json())
.then(data => {
    if (data.success) {
        // Switch to login form
    }
});
```

### Logout (`GET /logout/`)
```javascript
window.location.href = '/logout/';
```

## 🎯 Next Steps

1. Run `python setup_auth.py`
2. Create superuser with `python manage.py createsuperuser`
3. Start server with `python manage.py runserver`
4. Test login at http://127.0.0.1:8000/login_signup/
5. Access dashboard at http://127.0.0.1:8000/dashboard/

## 📚 Additional Resources

- [Django Custom User Model](https://docs.djangoproject.com/en/stable/topics/auth/customizing/)
- [Django Session Authentication](https://docs.djangoproject.com/en/stable/topics/auth/)
- [Password Validation](https://docs.djangoproject.com/en/stable/topics/auth/passwords/)

