# Django Task Manager API

A secure and robust RESTful API for a task management application, built with Python, Django, and Django REST Framework. This API allows users to register, log in, and perform CRUD (Create, Read, Update, Delete) operations on their tasks securely.

## Key Features
- **User Authentication**: Secure user registration and login functionality using **JSON Web Tokens (JWT)**.
- **Task Management**: Full CRUD capabilities for tasks.
- **Role-Based Permissions**: Users can only view, update, or delete their own tasks.
- **API Documentation**: Interactive API documentation provided via Swagger/OpenAPI. 

## Tech Stack
- **Backend**: Python, Django, Django REST Framework (DRF)
- **Authentication**: djangorestframework-simplejwt (JWT)
- **Database**: SQLite3 (for development)
- **API Documentation**: drf-yasg (Swagger)

## API Endpoints

| Method  | Endpoint                       | Description                     | Authentication |
|-------- |--------------------------------|---------------------------------|----------------|
| `POST`  | `/api/accounts/register/`      | Register a new user.            | None           |
| `POST`  | `/api/accounts/login/`         | Log in to get a JWT token.      | None           |
| `POST`  | `/api/accounts/login/refresh/` | Refresh an expired access token.| JWT Required   |
| `GET`   | `/api/tasks/`                  | Get a list of all your tasks.   | JWT Required   |
| `POST`  | `/api/tasks/`                  | Create a new task.              | JWT Required   |
| `GET`   | `/api/tasks/{id}/`             | Get details of a specific task. | JWT Required   |
| `DELETE`| `/api/tasks/{id}/`            | Delete a specific task.         | JWT Required   |
| `PUT`   | `/api/tasks/{id}/`             | Update a specific task.         | JWT Required   |


## How to Run This Project Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/shrii0406
   cd django-task-manager-api
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows: venv\Scripts\activate
   # On macOS/Linux: source venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt 
   ```
   
4. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```
   
5. **Start the Django server:**
   ```bash
   python manage.py runserver
   ```
   The API will be available at `http://127.0.0.1:8000/`.
   ✅ Run Instructions & Usage

Step 4: Server run karo

python manage.py runserver

Fir open karo:

👉 Admin Panel → http://127.0.0.1:8000/admin/


---

✅ Usage
Open browser: http://127.0.0.1:8000/

Register new account or login.

Admin Panel: http://127.0.0.1:8000/admin/

View Swagger API Docs: http://127.0.0.1:8000/swagger/

Password reset links appear in console (Email backend = console).



---
✅ Admin Login Details

Username: srishti

Password: Hellocodveda



---




























## How to Test the API

It is recommended to use an API testing tool like **Postman** to test the endpoints.

1.  **Register a user** by sending a `POST` request to `/api/accounts/register/`.
2.  **Log in** by sending a `POST` request to `/api/accounts/login/` with your credentials to receive an `access` token.
3.  For all protected endpoints (e.g., `/api/tasks/`), add an `Authorization` header with the value `Bearer <your_access_token>`.

![alt text](Image/image.png)