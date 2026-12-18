import sqlite3
from datetime import datetime  # to make sure the date is in the correct format
from database.db_manager import db, cur

Allowed_Status = ("Upcoming", "Completed", "Cancelled")

#instead of writing the column names in every query,
COLUMNS = "activity_id, title, location, activity_date, credit_hours, status"

def validate(title, location, activity_date, credit_hours, status):
    # Checks the input values in add activity function and update activity function
    if not title or not title.strip():
        raise ValueError("Title is required.") 
    if not location or not location.strip():   #strip() removes spaces
        raise ValueError("Location is required.")
    try:
        parsed_date = datetime.strptime(activity_date.strip(), "%Y-%m-%d")
        if parsed_date.strftime("%Y-%m-%d") != activity_date.strip():
            raise ValueError
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")
    
    if not isinstance(credit_hours, (int, float)) or isinstance(credit_hours, bool): #isinstace() checks if the variable is of the specified type,
        raise ValueError("Credit hours must be a number.")
    if credit_hours <= 0:
        raise ValueError("Credit hours must be greater than zero.")
    
    if status not in Allowed_Status:
        raise ValueError(f"Status must be one of {Allowed_Status}.")


def add_activity(title, location, activity_date, credit_hours, status="Upcoming"):
    # Adds a new activity after validating the input
    validate(title, location, activity_date, credit_hours, status)
    try:
        cur.execute(
            "INSERT INTO activities (title, location, activity_date, credit_hours, status) "
            "VALUES (?, ?, ?, ?, ?)",
            (title.strip(), location.strip(), activity_date.strip(), credit_hours, status),
        )
        db.commit()
    except sqlite3.IntegrityError:  #integrityError error related to the database
        db.rollback()               #returns the database to the state before the transaction started  
        raise ValueError("An activity with this title already exists.")


def get_all_activities():
    # Returns all activities ordered by date
    cur.execute(f"SELECT {COLUMNS} FROM activities ORDER BY activity_date")
    return cur.fetchall()


def get_upcoming_activities():
    """Return upcoming activities using the activity table's canonical columns."""
    cur.execute(
        f"SELECT {COLUMNS} FROM activities WHERE status = ? ORDER BY activity_date",
        ("Upcoming",),
    )
    return cur.fetchall()


def get_activity_by_id(activity_id):
    # Returns one activity by its id (or None if not found)
    cur.execute(f"SELECT {COLUMNS} FROM activities WHERE activity_id = ?", (activity_id,))  # there is a comma after activity_id because it is a tuple with one element
    return cur.fetchone()  


def update_activity(activity_id, title, location, activity_date, credit_hours, status):
    # Updates an existing activity after validating the input
    validate(title, location, activity_date, credit_hours, status)
    try:
        cur.execute(
            "UPDATE activities SET title=?, location=?, activity_date=?, credit_hours=?, status=? "
            "WHERE activity_id=?",
            (title.strip(), location.strip(), activity_date.strip(), credit_hours, status, activity_id),
        )
        if cur.rowcount == 0:  #  to know if there is no activity with the given id, if there is no activity with the given id, it will raise an error
             raise ValueError("Activity not found.")
        db.commit()
    except sqlite3.IntegrityError:
        db.rollback()
        raise ValueError("An activity with this title already exists.")


def delete_activity(activity_id):
    cur.execute("DELETE FROM activities WHERE activity_id = ?", (activity_id,))
    if cur.rowcount == 0:
     raise ValueError("Activity not found.")
    db.commit()

def search_activities(keyword):
    # Returns activities whose title or location contains the keyword
    like = f"%{keyword}%"    # we use % to match any characters before and after the keyword
    cur.execute(
        f"SELECT {COLUMNS} FROM activities WHERE title LIKE ? OR location LIKE ? "
        "ORDER BY activity_date",
        (like, like),
    )
    return cur.fetchall()


def get_all_activities_with_counts():
    # Returns activities plus the number of approved and pending registrations
    cur.execute("""
        SELECT a.activity_id, a.title, a.location, a.activity_date, a.credit_hours, a.status,
               SUM(CASE WHEN p.registration_status = 'Approved' THEN 1 ELSE 0 END) AS approved_count,
               SUM(CASE WHEN p.registration_status = 'Pending'  THEN 1 ELSE 0 END) AS pending_count
        FROM activities a
        LEFT JOIN participation p ON p.activity_id = a.activity_id
        GROUP BY a.activity_id
        ORDER BY a.activity_date
    """)
    return cur.fetchall()
