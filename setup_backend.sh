#!/bin/bash

# Lab Inventory Backend Setup Script for Linux/Mac

echo "================================================"
echo "Lab Inventory Backend Setup"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    exit 1
fi

echo "[1/5] Creating migrations..."
python3 manage.py makemigrations
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create migrations"
    exit 1
fi

echo ""
echo "[2/5] Applying migrations..."
python3 manage.py migrate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to apply migrations"
    exit 1
fi

echo ""
echo "[3/5] Collecting static files..."
python3 manage.py collectstatic --noinput
if [ $? -ne 0 ]; then
    echo "WARNING: Failed to collect static files (may not be critical)"
fi

echo ""
echo "[4/5] Creating superuser..."
echo "Please follow the prompts to create an admin account:"
python3 manage.py createsuperuser
if [ $? -ne 0 ]; then
    echo "WARNING: Failed to create superuser (you can create one later)"
fi

echo ""
echo "[5/5] Setup complete!"
echo ""
echo "================================================"
echo "Next Steps:"
echo "1. Run: python3 manage.py runserver"
echo "2. Visit: http://localhost:8000/admin/"
echo "3. Login with your superuser account"
echo "================================================"
echo ""

