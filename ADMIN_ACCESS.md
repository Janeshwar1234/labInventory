# 🔐 Admin Access Created

## Admin Account Credentials

**Email**: admin@example.com  
**Password**: Admin123!

## Where to Use These Credentials

### 1. Django Admin Panel
- **URL**: http://127.0.0.1:8000/admin/
- **Use for**: Managing labs, users, computer units
- **Features**: 
  - Add/edit/delete labs
  - Manage users
  - View all computer units
  - Bulk operations

### 2. Application Login
- **URL**: http://127.0.0.1:8000/login_signup/
- **Use for**: Regular app features
- **Features**:
  - View labs
  - Create/edit labs
  - Download data
  - Dashboard access

### 3. Test User Account
- **Email**: test@example.com
- **Password**: Test123!

## Quick Start

```bash
# Start the server
python manage.py runserver

# Access admin panel
# Go to: http://127.0.0.1:8000/admin/
# Login with: admin@example.com / Admin123!

# Access application
# Go to: http://127.0.0.1:8000/login_signup/
# Login with: admin@example.com / Admin123!
```

## View Lab Data

After logging in with admin account:
- **Go to**: http://127.0.0.1:8000/view_lab/?labId=CS-205
- **Should see**: All lab data, equipment counts, and computer units

## Create More Labs

### Option 1: Via Admin Panel
1. Login to http://127.0.0.1:8000/admin/
2. Click "Labs"
3. Click "Add Lab"
4. Fill in the form
5. Add Computer Units in the inline section

### Option 2: Via Application
1. Login to http://127.0.0.1:8000/login_signup/
2. Go to Create Lab page
3. Fill in the form
4. Submit

## Useful Links

- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Dashboard**: http://127.0.0.1:8000/dashboard/
- **Create Lab**: http://127.0.0.1:8000/create_lab/
- **View Lab**: http://127.0.0.1:8000/view_lab/
- **Download Data**: http://127.0.0.1:8000/download_data/
- **API Endpoint**: http://127.0.0.1:8000/api/inventory/

## Security Notes

- The password "Admin123!" meets security requirements:
  - ✅ Uppercase letter (A)
  - ✅ Number (123)
  - ✅ Special character (!)
- Change password after first login if needed
- In production, use a stronger password

## Sample Data Available

There's already a sample lab "CS-205" with:
- 25 computers, monitors, keyboards, mouse, chairs
- 10 computer units with assignments
- Lab requirements and notes
- 2 units not working (for testing)

## Troubleshooting

### Can't login to admin?
- Make sure server is running: `python manage.py runserver`
- Check URL: http://127.0.0.1:8000/admin/
- Verify credentials: admin@example.com / Admin123!

### Can't see CS-205 data?
- Run `python create_sample_data.py` to create sample data
- Check if lab exists: `python manage.py shell` then `from compmangement.models import Lab; print(Lab.objects.all())`

### View lab page shows nothing?
- Check browser console for JavaScript errors
- Verify `/api/inventory/` returns data
- Check if logged in as admin

## Next Steps

1. ✅ Admin account created
2. ✅ Sample data created  
3. ⏭️ Start server: `python manage.py runserver`
4. ⏭️ Login and test all features

Happy managing! 🎉

