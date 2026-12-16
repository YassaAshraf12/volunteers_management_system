import hashlib  
from database.db_manager import cur


def login_user(username,password):
    username=(username or "").strip()
    password=(password or "").strip()

    if not username or not password:
        return None
    hashed_pw=hashlib.sha256(password.encode("utf-8")).hexdigest()

    cur.execute(
        """
        SELECT user_id,username,role,full_name,total_hours
    FROM users 
    WHERE username = ? AND password = ?
    """,(username,hashed_pw),
    )    
    row = cur.fetchone()
    if not row:
        return None
    return {
        "user_id":row[0],
        "username":row[1],
        "role":row[2],
        "full_name":row[3],
        "total_hours":row[4],
    }
