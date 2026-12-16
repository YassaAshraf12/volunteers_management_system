import hashlib
from database.db_manager import db, cur

# (username, password, role, full_name, phone, skills)
USERS = [
    ("mona",    "vol123", "volunteer", "Mona Samir",    "01000000001", "First aid"),
    ("omar",    "vol123", "volunteer", "Omar Khaled",   "01000000002", "Photography"),
    ("nour",    "vol123", "volunteer", "Nour Adel",     "01000000003", "Teaching"),
    ("youssef", "vol123", "volunteer", "Youssef Tarek", "01000000004", "Driving"),
    ("salma",   "vol123", "volunteer", "Salma Hassan",  "01000000005", "Teaching, Organizing"),
    ("hana",    "vol123", "volunteer", "Hana Mostafa",  "01000000006", "Social media"),
]

# (title, location, activity_date, status, credit_hours)
ACTIVITIES = [
    ("Park Cleanup",         "Benha",      "2026-11-05", "Completed", 3.0),
    ("Blood Donation Drive", "Cairo",      "2026-11-20", "Completed", 4.0),
    ("Tutoring Day",         "Benha",      "2026-12-02", "Completed", 6.0),
    ("Tree Planting",        "Tanta",      "2026-12-18", "Cancelled", 3.5),
    ("Beach Cleanup",        "Alexandria", "2026-12-22", "Upcoming",  3.0),
    ("Food Bank Packing",    "Benha",      "2026-12-26", "Upcoming",  2.5),
]

# (username, activity title, registration_status, attendance_status, hours_earned)
PARTICIPATION = [
    ("vol1",    "Park Cleanup",         "Approved",  "Attended",     3.0),
    ("hana",    "Park Cleanup",         "Approved",  "Attended",     3.0),
    ("vol1",    "Blood Donation Drive", "Approved",  "Attended",     4.0),
    ("mona",    "Blood Donation Drive", "Approved",  "Attended",     4.0),
    ("nour",    "Blood Donation Drive", "Approved",  "Attended",     4.0),
    ("omar",    "Blood Donation Drive", "Approved",  "Not Attended", 0.0),
    ("youssef", "Blood Donation Drive", "Rejected",  "Not Attended", 0.0),
    ("nour",    "Tutoring Day",         "Approved",  "Attended",     6.0),
    ("salma",   "Tutoring Day",         "Approved",  "Attended",     6.0),
    ("omar",    "Tutoring Day",         "Approved",  "Attended",     6.0),
    ("salma",   "Tree Planting",        "Cancelled", "Not Attended", 0.0),
    ("mona",    "Beach Cleanup",        "Approved",  "Not Attended", 0.0),
    ("hana",    "Beach Cleanup",        "Approved",  "Not Attended", 0.0),
    ("vol1",    "Beach Cleanup",        "Pending",   "Not Attended", 0.0),
    ("omar",    "Beach Cleanup",        "Pending",   "Not Attended", 0.0),
    ("nour",    "Food Bank Packing",    "Approved",  "Not Attended", 0.0),
    ("mona",    "Food Bank Packing",    "Pending",   "Not Attended", 0.0),
    ("youssef", "Food Bank Packing",    "Pending",   "Not Attended", 0.0),
]


def seed_users():
    # Hash passwords with SHA-256 to match auth_model and db_manager
    hashed_users = [
        (u, hashlib.sha256(pw.encode("utf-8")).hexdigest(), role, name, phone, skills)
        for (u, pw, role, name, phone, skills) in USERS
    ]
    cur.executemany(
        "INSERT OR IGNORE INTO users (username, password, role, full_name, phone, skills) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        hashed_users,
    )
    db.commit()


def seed_activities():
    # Adds the demo activities (title is unique, so repeated runs are safe)
    cur.executemany(
        "INSERT OR IGNORE INTO activities (title, location, activity_date, status, credit_hours) "
        "VALUES (?, ?, ?, ?, ?)",
        ACTIVITIES,
    )
    db.commit()


def seed_participation():
    # Registers volunteers in activities, looking up the ids by username and title
    cur.executemany(
        "INSERT OR IGNORE INTO participation "
        "(user_id, activity_id, registration_status, attendance_status, hours_earned) "
        "VALUES ((SELECT user_id FROM users WHERE username = ?), "
        "(SELECT activity_id FROM activities WHERE title = ?), ?, ?, ?)",
        PARTICIPATION,
    )
    db.commit()


def update_total_hours():
    # Makes users.total_hours match the hours earned in the participation table
    cur.execute(
        "UPDATE users SET total_hours = "
        "COALESCE((SELECT SUM(hours_earned) FROM participation "
        "WHERE participation.user_id = users.user_id), 0)"
    )
    db.commit()


def seed_all():
    # Runs every seeding step in the right order
    seed_users()
    seed_activities()
    seed_participation()
    update_total_hours()
    print("Demo data added.")


if __name__ == "__main__":
    seed_all()
