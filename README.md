# Ouidah Reads

## Project Overview

Ouidah Reads is a simple library management application that helps members view and borrow available books and allows the librarian to track borrowed books through Django Admin.

## Features

- View books and their authors.
- Check book availability.
- Borrow available books.
- Prevent borrowing books that are already on loan.
- Automatically update book availability after borrowing.
- View books, members and loans through Django Admin.

## Technologies Used

- React
- Vite
- Python
- Django
- SQLite

## How to Run the Project

### Backend Setup

Open a terminal in the project folder and run:

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_data
python manage.py createsuperuser
python manage.py runserver
```

The backend runs at http://localhost:8000/

Django Admin is available at http://localhost:8000/admin/

### Frontend Setup

Open a second terminal in the project folder and run:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173/ to view the application.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/books/ | Retrieve all books |
| POST | /api/borrow/ | Borrow an available book |

## Automated Testing

An automated Django test was created to check that a member cannot borrow a book that is already on loan.

To run the test, open the backend terminal with the virtual environment activated:

```powershell
python manage.py test
```

The test was run successfully. The expected status code was deliberately changed from 400 to 200 to confirm that the test detects failures. It was then restored to 400, and the test passed again.

## AI Usage

ChatGPT was used to assist with understanding the project, setting up the backend and frontend, debugging errors and generating an automated test.


### Main Development Prompt
You are a senior full-stack software developer who teaches beginners. I am a beginner frontend developer with knowledge of HTML, CSS, and basic JavaScript and React.

My assessment is to build a simple library management application called Ouidah Reads using React, Django and SQLite.

The application should allow members to view books, check their availability and borrow available books. It should also allow the librarian to track borrowed books through Django Admin.

Help me build the application step by step, following the assessment instructions and the same approach used in the Pulse Fitness class project.

Guide me through setting up the project, creating the database models, building the API endpoints, connecting the React frontend to the Django backend, testing the application and documenting the project.

**Instructions and constraints:**

- Use simple, beginner-friendly language.
- Follow the assessment instructions and class materials.
- Explain what each command and important part of the code does.
- Use plain Django function views and JsonResponse.
- Do not introduce unnecessary features or advanced concepts.
- Do not add functionality outside the assessment requirements.
- Help me understand the code rather than just completing the work for me.
- Test each stage before moving to the next.
- Guide me on committing and pushing my progress to GitHub.

Organize your responses into clear, manageable steps, and allow me to complete each step before moving to the next.

### AI Test Prompt

Write a simple Django TestCase for Ouidah Reads that checks whether borrowing an unavailable book returns status code 400 and the error message "This book is already on loan". Use the existing Book, Member and Loan models. Keep the code beginner-friendly and do not modify existing functionality.

### AI Suggestions Reviewed

AI suggested adding extra frontend styling. After reviewing the assessment requirements, I decided to keep the interface simple and focus on the required functionality.

The generated automated test was reviewed and tested to confirm that it worked correctly.

## Demonstration Video

[Watch the Ouidah Reads demonstration video](https://drive.google.com/file/d/1Ml8s0C3pS_yoCDzJ5rCrfW7QIddKxcxc/view?usp=sharing)

## Author

Favour Nwokocha