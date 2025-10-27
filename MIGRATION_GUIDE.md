# Lab Inventory Backend - Migration Guide

This guide will help you set up the complete backend for your Lab Inventory Management System.

## Prerequisites
- Python 3.8 or higher
- Django 4.x or higher

## Setup Instructions

### 1. Back up your database (optional but recommended)
```bash
python manage.py dumpdata --exclude auth.permission --exclude contenttypes > backup.json
```

### 2. Delete old migrations (optional)
Since we're creating new models, you may want to delete the old migration files:
```bash
# Navigate to the migrations folder
cd labInventory/compmangement/migrations

# Delete old migration files (keep __init__.py)
# rm 0001_initial.py 0002_*.py etc.
```

### 3. Create new migrations
```bash
cd labInventory  # Make sure you're in the project root
python manage.py makemigrations
```

### 4. Apply migrations
```bash
python manage.py migrate
```

### 5. Create a superuser
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

## Important Notes

### Custom User Model
The system now uses a custom user model (`CustomUser`) with email-based authentication. 

**Important:** This is a breaking change and needs to be done BEFORE creating any users in the new system.

If you have existing data:
1. Export your data using `python manage.py dumpdata`
2. Delete the database (db.sqlite3)
3. Run migrations
4. Import data back (optional)

### New Model Structure

#### CustomUser Model
- Email-based authentication
- Stores user information (email, full_name)
- Replaces Django's default User model

#### Lab Model
- Represents a physical lab location
- Stores equipment counts (computers, monitors, etc.)
- Stores lab notes (issues, requirements)

#### ComputerUnit Model
- Individual computer tracking
- Links to parent Lab model
- Tracks unit status, assignments, and issues

## Features Implemented

### Authentication
- ✅ User login with email/password
- ✅ User signup with password validation
- ✅ Password reset functionality
- ✅ Logout functionality

### Lab Management
- ✅ Create new labs
- ✅ Edit existing labs
- ✅ View lab details
- ✅ Delete labs (via admin)

### Equipment Tracking
- ✅ Track computers, monitors, mice, keyboards, chairs, cables, CPU units
- ✅ Individual unit status tracking
- ✅ Unit assignment tracking
- ✅ Issue description tracking

### Data Export
- ✅ Export to CSV
- ✅ Export to JSON
- ✅ Export to PDF (text format)

### API Endpoints
- `/api/inventory/` - Get all labs with inventory
- `/api/create_lab/` - Create a new lab
- `/api/edit_lab/` - Update existing lab

## API Usage Examples

### Fetch All Labs
```javascript
fetch('/api/inventory/')
    .then(response => response.json())
    .then(data => console.log(data));
```

### Create Lab
```javascript
const labData = {
    labName: "CS-205",
    numComputers: 25,
    numMonitors: 25,
    detailedInventory: [
        {
            unit: 1,
            assignedTo: "Student 1",
            isWorking: true,
            issue: null
        }
    ]
};

fetch('/api/create_lab/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCsrfToken()
    },
    body: JSON.stringify(labData)
});
```

## Testing

### Run Development Server
```bash
python manage.py runserver
```

### Access Points
- Admin Panel: http://localhost:8000/admin/
- Dashboard: http://localhost:8000/dashboard/
- Login/Signup: http://localhost:8000/login_signup/

## Troubleshooting

### Issue: "AUTH_USER_MODEL settings changes"
If you see this error, you need to reset the database:
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Issue: CSRF Token errors
Make sure your HTML forms include the CSRF token:
```html
{% csrf_token %}
```

### Issue: Import errors
Make sure all new models are imported in admin.py and views.py

## Next Steps

1. Update HTML templates to include CSRF tokens
2. Add AJAX calls to handle form submissions
3. Update JavaScript to use the new API endpoints
4. Test all CRUD operations
5. Add proper error handling in frontend

## Support

If you encounter any issues:
1. Check Django logs for error messages
2. Verify migrations were applied successfully
3. Ensure the custom user model is properly configured in settings.py
4. Check that all dependencies are installed

