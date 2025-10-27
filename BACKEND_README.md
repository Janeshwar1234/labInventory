# Lab Inventory Management System - Backend

Complete Django backend for the Lab Inventory Management System.

## 🚀 Quick Start

### Windows
```bash
cd labInventory
setup_backend.bat
```

### Linux/Mac
```bash
cd labInventory
chmod +x setup_backend.sh
./setup_backend.sh
```

### Manual Setup
```bash
cd labInventory
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 📋 What's Implemented

### ✅ Authentication
- Email-based login system
- User registration with password validation
- Password reset functionality
- Secure session management

### ✅ Lab Management
- Create labs with equipment tracking
- Edit existing lab configurations
- View detailed lab information
- Delete labs (admin interface)

### ✅ Equipment Tracking
The system tracks:
- **Computers** - Number and individual unit status
- **Monitors** - Total count
- **Mouse** - Total count
- **Keyboards** - Total count
- **Chairs** - Total count
- **Ethernet Cables** - Total count
- **CPU Units** - Total count

### ✅ Detailed Computer Inventory
For each computer unit:
- Unit number identification
- Assigned person/department
- Working status (Working/Not Working)
- Issue descriptions

### ✅ Lab Notes & Requirements
- Current issues in the lab
- Future requirements for planning
- Immediate urgent needs

### ✅ Data Export
- **CSV Export** - Spreadsheet format
- **JSON Export** - API-compatible format
- **PDF Export** - Text-based report

## 📁 File Structure

```
labInventory/
├── compmangement/           # Main app
│   ├── models.py           # Database models
│   ├── views.py            # Business logic
│   ├── urls.py             # URL routing
│   ├── admin.py            # Admin interface
│   └── migrations/         # Database migrations
├── static/
│   └── js/
│       ├── script.js       # Existing frontend logic
│       └── frontend-api.js # New API client
├── templates/              # HTML templates
├── BACKEND_SUMMARY.md      # Detailed documentation
├── MIGRATION_GUIDE.md      # Migration instructions
└── setup_backend.bat/sh    # Setup scripts
```

## 🔑 Key Models

### CustomUser
Email-based authentication system.
- Email (unique identifier)
- Full name
- Password (securely hashed)

### Lab
Main lab inventory container.
- Lab name
- Equipment counts
- Requirements and notes
- Created by user

### ComputerUnit
Individual computer tracking.
- Unit number
- Assigned to
- Working status
- Issue description

## 🌐 API Endpoints

### Get All Labs
```
GET /api/inventory/
Response: JSON array of all labs with detailed inventory
```

### Create Lab
```
POST /api/create_lab/
Body: JSON lab data
Response: Success confirmation
```

### Authentication
```
POST /login/        - User login
POST /signup/       - User registration
GET  /logout/       - User logout
POST /forgot_password/ - Password reset
```

## 💻 Usage Examples

### Create a New Lab

```javascript
const labData = {
    labName: "CS-205",
    numComputers: 25,
    numMonitors: 25,
    numMouse: 25,
    numKeyboards: 25,
    numChairs: 25,
    numCables: 30,
    numCpu: 25,
    issuesInLab: "No current issues",
    futureRequirements: "Plan to upgrade RAM next quarter",
    immediateRequirements: "",
    detailedInventory: [
        {
            unit: 1,
            assignedTo: "Student 1",
            isWorking: true,
            issue: null
        },
        {
            unit: 2,
            assignedTo: "Student 2",
            isWorking: false,
            issue: "Blue screen error on boot"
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
})
.then(response => response.json())
.then(data => console.log('Lab created:', data));
```

### Fetch All Labs

```javascript
fetch('/api/inventory/')
    .then(response => response.json())
    .then(data => {
        console.log('Labs:', data);
        // data is an array of lab objects
    });
```

## 🎯 Next Steps

1. **Run the setup script** to create database and migrations
2. **Create a superuser** account for admin access
3. **Update your HTML templates** to include CSRF tokens
4. **Update JavaScript** to use the new API endpoints
5. **Test all features** in the development environment

## 📚 Documentation

- **BACKEND_SUMMARY.md** - Detailed feature documentation
- **MIGRATION_GUIDE.md** - Step-by-step migration instructions
- **This file** - Quick reference guide

## 🔧 Configuration

### Settings (settings.py)
```python
AUTH_USER_MODEL = 'compmangement.CustomUser'
LOGIN_URL = '/login_signup/'
LOGIN_REDIRECT_URL = '/dashboard/'
LOGOUT_REDIRECT_URL = '/login_signup/'
```

### URLs
All URLs are configured in `compmangement/urls.py`

### Database
Default SQLite database (can be changed to PostgreSQL, MySQL, etc.)

## 🐛 Troubleshooting

### "AUTH_USER_MODEL settings changes"
Solution: Delete db.sqlite3 and run migrations again

### CSRF Token Errors
Solution: Add `{% csrf_token %}` to all forms

### Import Errors
Solution: Check that all models are registered in admin.py

### Migration Issues
Solution: Run `python manage.py makemigrations` and `python manage.py migrate`

## 📞 Support

For issues or questions:
1. Check the troubleshooting guide in MIGRATION_GUIDE.md
2. Review Django logs for error messages
3. Verify all migrations were applied successfully
4. Ensure Python and Django versions are compatible

## 🎉 Features Completed

✅ User authentication with email login  
✅ Lab creation and editing  
✅ Equipment inventory tracking  
✅ Individual computer unit management  
✅ Detailed issue tracking  
✅ Lab requirements and notes  
✅ CSV/JSON/PDF data export  
✅ RESTful API endpoints  
✅ Django admin interface  
✅ Secure password handling  

## 📝 License

This backend is part of the Lab Inventory Management System project.

