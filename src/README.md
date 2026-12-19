# Mergington High School Activities API

A FastAPI application that allows anyone to view extracurricular activities
while requiring a teacher login to register or unregister students.

## Features

- View all available extracurricular activities
- Authenticate a teacher
- Register or unregister students from activities

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn
   ```

2. Create a local teacher account file:

   ```
   cp src/teachers.json.example src/teachers.json
   ```

   Edit `src/teachers.json` and replace the example username and password.
   This file is ignored by Git so credentials are not committed.

3. Run the application:

   ```
   python app.py
   ```

4. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/auth/login`                                                     | Authenticate a teacher and receive a session token               |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Register a student (requires a teacher bearer token)             |
| DELETE | `/activities/{activity_name}/unregister?email=student@mergington.edu` | Unregister a student (requires a teacher bearer token)       |

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

Activity data is stored in memory, which means it will be reset when the
server restarts. Teacher credentials are read from `src/teachers.json`.
