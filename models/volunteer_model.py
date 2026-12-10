import hashlib
import sqlite3
from database.db_manager import cur, db


# Hash password using SHA-256 before storing it
def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# Add a new volunteer to users table after validating required fields
def add_volunteer(full_name, username, password, phone="", skills=""):
    full_name = full_name.strip()
    username = username.strip()
    phone = phone.strip()
    skills = skills.strip()

    if not full_name or not username or not password:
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
        return False, "Username already exists."
    except sqlite3.Error as err:
        return False, f"Database error: {err}"


# Fetch volunteers with optional search query and skill filter
def get_volunteers(search="", skill=""):
    sql = """
        SELECT user_id, username, full_name, phone, skills, total_hours
        FROM users
        WHERE LOWER(role) = 'volunteer'
    """
    params = []

    if search.strip():
        s = f"%{search.strip()}%"
        sql += " AND (full_name LIKE ? OR username LIKE ? OR phone LIKE ?)"
        params.extend([s, s, s])

    if skill.strip() and skill.strip() != "All":
        sql += " AND skills LIKE ?"
        params.append(f"%{skill.strip()}%")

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