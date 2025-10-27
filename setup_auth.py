"""
Setup script to reset database and create migrations for CustomUser model
Run this script before starting the server for the first time or after model changes.
"""

import os
import sys
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'labInventory.settings')
django.setup()

from django.core.management import execute_from_command_line

def reset_and_migrate():
    """Reset database and run migrations"""
    print("=" * 60)
    print("Setting up CustomUser authentication system...")
    print("=" * 60)
    
    # Delete old database if it exists
    if os.path.exists('db.sqlite3'):
        print("\n1. Deleting old database...")
        os.remove('db.sqlite3')
        print("   ✓ Old database deleted")
    
    # Delete old migrations
    print("\n2. Cleaning old migrations...")
    migrations_dir = 'compmangement/migrations'
    if os.path.exists(migrations_dir):
        for file in os.listdir(migrations_dir):
            if file.endswith('.py') and file != '__init__.py':
                file_path = os.path.join(migrations_dir, file)
                if os.path.isfile(file_path):
                    os.remove(file_path)
                    print(f"   ✓ Deleted {file}")
    
    # Run makemigrations
    print("\n3. Creating migrations...")
    execute_from_command_line(['manage.py', 'makemigrations'])
    print("   ✓ Migrations created")
    
    # Run migrate
    print("\n4. Applying migrations...")
    execute_from_command_line(['manage.py', 'migrate'])
    print("   ✓ Migrations applied")
    
    print("\n" + "=" * 60)
    print("Setup complete! Now you can:")
    print("  1. Create a superuser: python manage.py createsuperuser")
    print("  2. Run the server: python manage.py runserver")
    print("  3. Access admin: http://127.0.0.1:8000/admin/")
    print("=" * 60)

if __name__ == '__main__':
    reset_and_migrate()

