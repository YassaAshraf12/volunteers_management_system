import sqlite3

db = sqlite3.connect("VMS.db")
cur = db.cursor()
db.execute("PRAGMA foreign_keys = ON;")

# users_table
def setup_database():
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        full_name TEXT NOT NULL,
        phone TEXT NOT NULL,
        skills TEXT,
        total_hours REAL DEFAULT 0.0
        )
    """)
    # activities_table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS activities (
        activity_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL UNIQUE,
        location TEXT NOT NULL,
        activity_date TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'Upcoming',
        credit_hours REAL NOT NULL 
        )
    """)
    #  participation_table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS participation(
        participation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        activity_id INTEGER,
        attendance_status TEXT DEFAULT NULL,                                      
        registration_status TEXT DEFAULT 'Pending',
        hours_earned REAL DEFAULT 0.0,
        UNIQUE(user_id,activity_id),
        FOREIGN key (user_id) REFERENCES users (user_id) ON DELETE CASCADE,
        FOREIGN KEY (activity_id) REFERENCES activities (activity_id) ON DELETE CASCADE
        )
        """)
    # default_accounts
    cur.execute("""
        INSERT OR IGNORE INTO users(username,password,role,full_name,phone)
        VALUES('admin','admin123','admin','System Admin','01229753880')
    """)
    cur.execute("""
        INSERT OR IGNORE INTO users(username,password,role,full_name,phone)
        VALUES('vol1','vol123','volunteer','Ahmed Ayman','01016159699')
    """)
    cur.execute("""
        INSERT OR IGNORE INTO activities(title, location, activity_date, credit_hours)
        VALUES('feed the cat','egypt','sunday',3)
    """)
    db.commit()


setup_database() 
 #'Not Attended'