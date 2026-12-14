import hashlib
import sqlite3
from database.db_manager import cur, db


# Hash password using SHA-256 before storing it
def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# Add a new volunteer to users table after validating required fields
def add_volunteer(full_name, username, password, phone="", skills=""):
    full_name = (full_name or "").strip()
    username = (username or "").strip()
    phone = (phone or "").strip()
    skills = (skills or "").strip()

    if not full_name or not username or not password or not password.strip():
        return False, "Full name, username, and password are required."

    pw_hash = hash_password(password)

    try:
        cur.execute(
            """
            INSERT INTO users (username, password, role, full_name, phone, skills, total_hours)
            VALUES (?, ?, 'volunteer', ?, ?, ?, 0.0)
            """,
            (username, pw_hash, full_name, phone, skills),
        )
        db.commit()
        return True, "Volunteer added successfully."
    except sqlite3.IntegrityError:
        db.rollback()
        return False, "Username already exists."
    except sqlite3.Error as err:
        db.rollback()
        return False, f"Database error: {err}"


# Update an existing volunteer's details (password is updated only if provided)
def update_volunteer(user_id, full_name, username, phone="", skills="", password=""):
    full_name = (full_name or "").strip()
    username = (username or "").strip()
    phone = (phone or "").strip()
    skills = (skills or "").strip()

    if not full_name or not username:
        return False, "Full name and username are required."

    try:
        if password and password.strip():
            pw_hash = hash_password(password)
            cur.execute(
                """
                UPDATE users
                SET full_name = ?, username = ?, phone = ?, skills = ?, password = ?
                WHERE user_id = ? AND LOWER(role) = 'volunteer'
                """,
                (full_name, username, phone, skills, pw_hash, user_id),
            )
        else:
            cur.execute(
                """
                UPDATE users
                SET full_name = ?, username = ?, phone = ?, skills = ?
                WHERE user_id = ? AND LOWER(role) = 'volunteer'
                """,
                (full_name, username, phone, skills, user_id),
            )

        if cur.rowcount == 0:
            return False, "Volunteer not found."

        db.commit()
        return True, "Volunteer updated successfully."
    except sqlite3.IntegrityError:
        db.rollback()
        return False, "Username already exists."
    except sqlite3.Error as err:
        db.rollback()
        return False, f"Database error: {err}"


# Delete a volunteer and their participation records
def delete_volunteer(user_id):
    try:
        cur.execute(
            "SELECT user_id FROM users WHERE user_id = ? AND LOWER(role) = 'volunteer'",
            (user_id,),
        )
        if not cur.fetchone():
            return False, "Volunteer not found."

        cur.execute("DELETE FROM participation WHERE user_id = ?", (user_id,))
        cur.execute(
            "DELETE FROM users WHERE user_id = ? AND LOWER(role) = 'volunteer'",
            (user_id,),
        )
        db.commit()
        return True, "Volunteer deleted successfully."
    except sqlite3.Error as err:
        db.rollback()
        return False, f"Database error: {err}"


# Fetch volunteers with optional search query and skill filter
def get_volunteers(search="", skill=""):
    sql = """
        SELECT user_id, username, full_name, phone, skills, total_hours
        FROM users
        WHERE LOWER(role) = 'volunteer'
    """
    params = []

    search_clean = (search or "").strip()
    if search_clean:
        s = f"%{search_clean}%"
        sql += " AND (full_name LIKE ? OR username LIKE ? OR phone LIKE ?)"
        params.extend([s, s, s])

    skill_clean = (skill or "").strip()
    if skill_clean and skill_clean != "All":
        sql += " AND skills LIKE ?"
        params.append(f"%{skill_clean}%")

    sql += " ORDER BY user_id DESC"

    cur.execute(sql, params)
    rows = cur.fetchall()

    volunteers = []
    for r in rows:
        volunteers.append({
            "user_id": r[0],
            "username": r[1],
            "full_name": r[2],
            "phone": r[3],
            "skills": r[4],
            "total_hours": r[5],
        })
    return volunteers


# Return a sorted list of unique skills across all volunteers
def get_skills_list():
    vols = get_volunteers()
    skills = set()
    for v in vols:
        if v["skills"]:
            for item in v["skills"].split(","):
                item = item.strip()
                if item:
                    skills.add(item)
    return sorted(skills)