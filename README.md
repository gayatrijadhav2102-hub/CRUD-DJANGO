📝 Django Task CRUD App
A simple, robust CRUD (Create, Read, Update, Delete) application built with Django 5.0+ using Function-Based Views and Django Forms.

🚀 Getting Started
1. Prerequisites
Python 3.10+

Pip (Python package manager)

2. Installation & Setup
Clone the repository and navigate to the project folder:
# Install Django
pip install django

# Create the database tables
python manage.py migrate

# Create a superuser (optional, for admin access)
python manage.py createsuperuser

# Start the development server
python manage.py runserver
Open your browser and go to http://127.0.0.1:8000/

🛠 Features
1. Read (List View)
Displays all tasks from the database.

Provides links to Create, Edit, or Delete specific items.

2. Create & Update
Uses a single TaskForm to handle both adding new tasks and editing existing ones.

Includes CSRF protection for secure form submissions.

Form validation prevents saving empty or invalid data.

3. Delete
Includes a confirmation step to prevent accidental data loss.

Only handles deletion via POST requests for security.

💡Key Logic Highlights
Form Instance Handling: > In task_update, we use TaskForm(request.POST or None, instance=task). This automatically populates the form with existing data when editing.
Redirection: > After every successful Write/Update/Delete action, the user is redirected back to the main list using redirect('task-list') to ensure a smooth UX.
