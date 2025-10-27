"""
Create a superuser account for Django admin
Run: python create_superuser.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'labInventory.settings')
django.setup()

from compmangement.models import CustomUser

def create_superuser():
    email = input('Enter email address: ')
    full_name = input('Enter full name: ')
    password = input('Enter password (must have uppercase, number, special char): ')
    
    # Validate password
    import re
    has_upper = bool(re.search(r'[A-Z]', password))
    has_number = bool(re.search(r'[0-9]', password))
    has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    
    if not (has_upper and has_number and has_special):
        print("ERROR: Password must contain:")
        print("- At least one uppercase letter")
        print("- At least one number")
        print("- At least one special character")
        return
    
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
    
    print(f"\nYou can now:")
    print(f"1. Login to admin at: http://127.0.0.1:8000/admin/")
    print(f"2. Login to app at: http://127.0.0.1:8000/login_signup/")
    print(f"   Email: {email}")
    print(f"   Password: {password}")

if __name__ == '__main__':
    create_superuser()

