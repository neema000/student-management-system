Student Management System
=========================

Project Overview:
-----------------
This is a web-based Student Management System developed using Django.
It allows users to manage student records through a simple dashboard interface.

Technologies Used:
------------------
Backend:
- Python 3
- Django Framework

Frontend:
- HTML5
- CSS3
- JavaScript (optional for UI interactions)

Database:
- SQLite (default Django database)

Tools & Environment:
--------------------
- Visual Studio Code (Code Editor)
- Git & GitHub (Version Control)
- Virtual Environment (venv)
- Django Development Server

Project Structure:
------------------
- templates/       → HTML templates (UI)
- static/          → CSS, JS, Images
- students/        → App containing models, views, urls
- manage.py        → Django project manager

How to Run:
-----------
1. Create virtual environment:
   python -m venv venv

2. Activate environment:
   venv\Scripts\activate

3. Install Django:
   pip install django

4. Run migrations:
   python manage.py migrate

5. Start server:
   python manage.py runserver

6. Open in browser:
   http://127.0.0.1:8000/

Features:
---------
- View student list
- Add new student
- Simple UI 
- Update/Delete functionality
- Search students
- Authentication system
- REST API integration

Future Enhancements:
--------------------
addition of chatbot

