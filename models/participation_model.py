from database.db_manager import db, cur

def register_for_activity(user_id, activity_id):
    # Register user for activity
    try:
        # Check if already registered
        cur.execute("SELECT * FROM participation WHERE user_id =? AND activity_id =?",(user_id,activity_id))
        old_record = cur.fetchone()
        if old_record is not None:
            return False
        # Create new participation record
        cur.execute("""
            INSERT INTO participation (user_id, activity_id, attendance_status, registration_status, hours_earned) 
            VALUES (?, ?, ?, ?, ?)""", (user_id, activity_id, "Not Attended", 'Pending', 0.0))
        db.commit()
        return True

    except Exception:
        # Rollback on error
        db.rollback()
        return False

def get_my_participations(user_id):
    # Get all participation for a user with activity title.
    cur.execute("""
        SELECT activities.title AS activity_title,
        participation.attendance_status, participation.registration_status, participation.hours_earned
        FROM participation JOIN activities ON participation.activity_id = activities.activity_id 
        WHERE participation.user_id = ? 
    """, (user_id, ) )
    display_my_records = cur.fetchall()
    return display_my_records

def get_pending_requests():
    # Get all pending registration requests with user and activity names.
    cur.execute("""
        SELECT participation.participation_id,
        users.full_name AS volunteer_full_name,
        activities.title AS activity_name
        FROM participation 
        JOIN users ON participation.user_id = users.user_id
        JOIN activities ON participation.activity_id = activities.activity_id
        WHERE participation.registration_status = 'Pending'
    """)
    display_requests = cur.fetchall()
    return display_requests

def update_registration_status(participation_id, new_status):
    # Approve or reject a registration request.
    if new_status not in ['Approved','Rejected']:
            return False
    try:
        cur.execute("""
            UPDATE participation
            SET registration_status = ?
            WHERE participation_id = ? AND registration_status = 'Pending'
        """, (new_status, participation_id) )
        db.commit()
        if cur.rowcount == 1:
            return True
        else:
            return False 
    except Exception:
        db.rollback()
        return False

def get_activity_participants(activity_id):
    # Get approved participants in an activity
    cur.execute("""
        SELECT participation.participation_id, participation.attendance_status, participation.hours_earned, 
        users.full_name AS volunteer_full_name
        FROM participation
        JOIN users ON participation.user_id = users.user_id
        WHERE participation.activity_id = ? AND participation.registration_status = 'Approved'
    """, (activity_id, ) )
    display_participants = cur.fetchall()
    return display_participants

def update_attendance_and_hours(participation_id, attendance_status):
    # Update attendance and total hours for a volunteer
    if attendance_status not in ['Attended','Absent']:
        return False
    try:
        cur.execute("SELECT activity_id, user_id FROM participation WHERE participation_id = ?", (participation_id, ) )
        record = cur.fetchone()
        if record is None:
            return False
        activity_id = record[0]
        user_id = record[1]

        if attendance_status == 'Attended':
            cur.execute("SELECT credit_hours FROM activities WHERE activity_id = ? ", (activity_id, ) )
            hours_to_add = cur.fetchone()[0]
        else:
            hours_to_add = 0.0

        cur.execute("""
                UPDATE  participation
                SET attendance_status = ?, hours_earned = ?
                WHERE participation_id = ?
            """, (attendance_status, hours_to_add, participation_id))
        # save rowcount before next update overwrites it 
        participation_updated = cur.rowcount
        cur.execute("SELECT SUM(hours_earned) AS total_hours FROM participation WHERE user_id = ?", (user_id, ) )
        total_hours = cur.fetchone()[0]
        # SUM returns None if user has no hours yet
        if total_hours is None:
            total_hours = 0.0
        cur.execute("""
            UPDATE users
            SET total_hours = ? 
            WHERE user_id = ?
        """, (total_hours, user_id) )
        db.commit()
        if participation_updated == 1:
            return True
        else:
            return False  
    except Exception:
        # Undo all changes if any error happens
        import traceback
        traceback.print_exc()
        db.rollback()
        return False

def get_registered_activity_ids(user_id):
    cur.execute("""
        SELECT activity_id FROM participation
        WHERE user_id =?
    """, (user_id, ))
    results =[]
    for item in cur.fetchall():
        results.append(item[0])
    return results
    