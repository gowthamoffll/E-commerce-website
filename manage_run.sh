#!/bin/bash
cd "$(dirname "$0")"
echo "Starting Maison Django server at http://127.0.0.1:8000"
echo "Admin: http://127.0.0.1:8000/admin  (admin / admin123)"
python manage.py runserver
