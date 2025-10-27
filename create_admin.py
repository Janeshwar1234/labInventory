"""
Create a superuser account non-interactively
Run: python create_admin.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'labInventory.settings')
django.setup()

from compmangement.models import CustomUser

def create_admin():
    email = 'admin@example.com'
    full_name = 'Admin User'
    password = 'Admin123!'
    
    # Check if user exists
    if CustomUser.objects.filter(email=email).exists():
        user = CustomUser.objects.get(email=email)
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save()
        print(f"Updated existing user {email} to superuser")
    else:
        # Create new superuser
        user = CustomUser.objects.create_user(
            email=email,
            full_name=full_name,
            password=password
        )
        user.is_staff = True
        user.is_superuser = True
        user.save()
        print(f"Created superuser: {email}")
    
    print(f"\nLogin Credentials:")
    print(f"Email: {email}")
    print(f"Password: {password}")
    print(f"\nYou can now:")
    print(f"1. Login to admin at: http://127.0.0.1:8000/admin/")
    print(f"2. Login to app at: http://127.0.0.1:8000/login_signup/")

if __name__ == '__main__':
    create_admin()

