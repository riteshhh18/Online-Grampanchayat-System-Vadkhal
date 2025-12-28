Online Grampanchayat System (Vadkhal)
This is a Django-based web application designed to manage the digital records and administrative services of the Vadkhal Village Grampanchayat.

Features
Member Management: Track details of Grampanchayat members.

Awards & Gallery: Showcase village achievements and photos.

Contact Information: Important phone numbers and directory for the village.

Village Information: General details and data about Vadkhal village.

How to Run (Setup Instructions)
1. Prerequisites
Make sure you have Python 3.10 or higher installed on your system. You can check your version by running:

Bash

python --version
2. Install Dependencies
This project requires Django and a legacy module for Python 3.13 compatibility. Run the following command in your terminal:

Bash

pip install django legacy-cgi
3. Navigate to Project Directory
Ensure your terminal is inside the folder containing manage.py:

Bash

cd grampanchayat
4. Database Setup (Migrations)
Apply the database migrations to set up the local SQLite database:

Bash

python manage.py migrate
5. Start the Development Server
Run the following command to start the local server:


6. Access the Application
Open your web browser and go to: http://127.0.0.1:8000/

Technical Details
Framework: Django (Python)

Database: SQLite3

Environment: Compatible with Python 3.13+Bash

python manage.py runserver
