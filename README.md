# Simplified ERP Backend in Django

This project is a simplified Enterprise Resource Planning (ERP) backend built with Django and Django Rest Framework. It manages Employees, Departments, and Projects, featuring role-based access control and reporting endpoints.

## Features

-   **CRUD Operations**: Full Create, Read, Update, Delete functionality for Departments, Employees, and Projects.
-   **RESTful API**: A clean API interface exposed via Django Rest Framework.
-   **Role-Based Access Control**:
    -   **Admin**: Full control over all data.
    -   **Manager**: Can manage employees within their department and oversee projects.
    -   **Employee**: Read-only access to their own data and assigned projects.
-   **Reporting**: API endpoints for key business metrics.
-   **Authentication**: Secure token-based authentication using JWT.
-   **Pagination & Search**: Efficiently browse and search through large datasets.
-   **Data Export**: Export reports to CSV.

---

## Setup and Installation

### Prerequisites

-   Python 3.8+
-   pip

### Installation Steps

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-link>
    cd erp_project
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Unix/macOS
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply database migrations:**
    ```bash
    python manage.py migrate
    ```

5.  **Seed the database with sample data:**
    This command will create an admin, a manager, and several employees, departments, and projects.
    ```bash
    python manage.py seed_data
    ```
    **Sample User Credentials:**
    -   **Admin**: `username: admin`, `password: adminpass`
    -   **Manager**: `username: manager`, `password: managerpass`
    -   **Employee**: `username: employee1`, `password: emppass`

6.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```
    The API will be available at `http://127.0.0.1:8000/`.

---

## API Endpoints

### Authentication

-   `POST /api/token/`: Obtain a JWT access and refresh token.
    -   **Body**: `{ "username": "your_username", "password": "your_password" }`
-   `POST /api/token/refresh/`: Refresh an expired access token.
    -   **Body**: `{ "refresh": "your_refresh_token" }`

### Core Resources

| Endpoint           | Method | Description                                       | Access       |
| ------------------ | ------ | ------------------------------------------------- | ------------ |
| `/api/departments/`| `GET`, `POST`, `PUT`, `DELETE` | Manage Departments.           | Admin        |
| `/api/employees/`  | `GET`, `POST`, `PUT`, `DELETE` | Manage Employees.             | Admin/Manager|
| `/api/projects/`   | `GET`, `POST`, `PUT`, `DELETE` | Manage Projects.              | Admin/Manager|

### Reporting

| Endpoint                                       | Method | Description                                  | Access       |
| ---------------------------------------------- | ------ | -------------------------------------------- | ------------ |
| `/api/reports/employees-by-department/`        | `GET`  | Get employee count for each department.      | Admin/Manager|
| `/api/reports/salary-cost-per-department/`     | `GET`  | Get total salary cost for each department.   | Admin/Manager|
| `/api/reports/active-projects/`                | `GET`  | Get a list of all currently active projects. | Admin/Manager|
| `/api/reports/export-active-projects-csv/`     | `GET`  | Download a CSV of active projects.           | Admin/Manager|

*Note: All endpoints require a valid JWT in the `Authorization: Bearer <token>` header.*