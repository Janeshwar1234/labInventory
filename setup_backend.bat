@echo off
REM Lab Inventory Backend Setup Script for Windows

echo ================================================
echo Lab Inventory Backend Setup
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo [1/5] Creating migrations...
python manage.py makemigrations
if errorlevel 1 (
    echo ERROR: Failed to create migrations
    pause
    exit /b 1
)

echo.
echo [2/5] Applying migrations...
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Failed to apply migrations
    pause
    exit /b 1
)

echo.
echo [3/5] Collecting static files...
python manage.py collectstatic --noinput
if errorlevel 1 (
    echo WARNING: Failed to collect static files (may not be critical)
)

echo.
echo [4/5] Creating superuser...
echo Please follow the prompts to create an admin account:
python manage.py createsuperuser
if errorlevel 1 (
    echo WARNING: Failed to create superuser (you can create one later)
)

echo.
echo [5/5] Setup complete!
echo.
echo ================================================
echo Next Steps:
echo 1. Run: python manage.py runserver
echo 2. Visit: http://localhost:8000/admin/
echo 3. Login with your superuser account
echo ================================================
echo.
pause

