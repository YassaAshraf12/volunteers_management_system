# VolunteerHub – Volunteer Management System

A simple desktop application for managing volunteers, activities, registrations, attendance, and reporting using **Python**, **CustomTkinter**, and **SQLite**.

Built as a course project for **Introduction to Information Systems** at the Faculty of Computers and Artificial Intelligence, Benha University (2026–2027, 1st Semester).

## Features

- **Login & Authentication:** Role-based login (`Admin` / `Volunteer`) with passwords hashed using SHA-256.
- **Volunteers Management (Admin):** Add, edit, and delete volunteers, search by name, username, or phone, and filter by skill.
- **Activities Management:** Admins can add, edit, delete, and search activities with input validation and registration counts (`Approved / Pending`). Volunteers can browse upcoming activities.
- **Participation & Attendance:** Volunteers can register for upcoming activities and track their registration status, attendance, and earned hours. Admins can approve/reject requests and mark approved participants as `Attended` or `Absent` with automatic hours calculation.
- **Reports & Statistics (Admin):** Summary cards (total volunteers, total activities, total earned hours, and attendance percentage), top-3 volunteers leaderboard, and a per-activity summary table.

## Tech Stack

- **Python 3**
- **CustomTkinter** (Desktop GUI)
- **SQLite (`sqlite3`)** with `PRAGMA foreign_keys = ON`, `ON DELETE CASCADE`, and `UNIQUE` constraints
- **Standard Library:** `hashlib` (SHA-256 hashing) and `datetime` (date validation)

## Demo Accounts

The database (`VMS.db`) is created automatically on first launch and populated with sample data if empty.

| Role | Username | Password |
| :--- | :--- | :--- |
| **Admin** | `admin` | `admin123` |
| **Volunteer** | `vol1` | `vol123` |

## How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/YassaAshraf12/volunteers_management_system.git](https://github.com/YassaAshraf12/volunteers_management_system.git)
   cd volunteers_management_system
   ```

2. Install CustomTkinter:
   ```bash
   pip install customtkinter
   ```

3. Run the application:
   ```bash
   python main.py
   ```
   *(On Windows, if you have multiple Python versions installed, use `py main.py` or `py -3.14 main.py`.)*

## Project Structure

```text
volunteers_management_system/
├── main.py
├── database/
│   ├── db_manager.py
│   └── seed_data.py
├── models/
│   ├── auth_model.py
│   ├── volunteer_model.py
│   ├── activity_model.py
│   ├── participation_model.py
│   └── report_model.py
└── gui/
    ├── login_view.py
    ├── dashboard_view.py
    ├── volunteers_view.py
    ├── activities_view.py
    ├── participation_view.py
    └── reports_view.py
```

## Database Tables

- **`users`** – Stores admin and volunteer accounts, profile details, and `total_hours`.
- **`activities`** – Stores activity title, location, date (`YYYY-MM-DD`), status (`Upcoming`, `Completed`, `Cancelled`), and `credit_hours`.
- **`participation`** – Connects `users` and `activities` (many-to-many) and tracks `registration_status`, `attendance_status`, and `hours_earned`.

## Team Members

| Name | Component |
| :--- | :--- |
| **Yassa Ashraf Asaad** | Authentication, database setup, dashboard, `main.py`, and login view |
| **Youssef Ahmed Sayed** | Volunteers management (`volunteers_view.py`, `volunteer_model.py`) |
| **Yoanna Ekramy Awad** | Activities management & available activities (`activities_view.py`, `activity_model.py`) |
| **Hager Mostafa Elsayed** | Participation & attendance (`participation_view.py`, `participation_model.py`) |
| **Hana Osama Farouk** | Reports & statistics (`reports_view.py`, `report_model.py`) |

**Teaching Assistant:** Taha Talaat
