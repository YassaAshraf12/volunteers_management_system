import sqlite3

con = sqlite3.connect("VMS.db")
cursor = con.cursor()

# function returns total number of volunteers

def get_Volunteers_Number():
        cursor.execute('''
        SELECT COUNT(*) FROM users WHERE role = 'volunteer' 
                        ''')
        r= cursor.fetchone()
        return r[0]    

# function returns total number of activities

def get_Activities_Number():    
        cursor.execute('''
        SELECT COUNT (*) FROM activities
    ''')
        r=cursor.fetchone()
        return r[0]
        
# function returns total number of earned hours        

def get_Total_Hours( ):
        cursor.execute('''
        SELECT SUM(hours_earned) FROM participation WHERE attendance_status = 'Attended'
    ''')
        r=cursor.fetchone()
        return r[0]

# function returns the general percentage of activities' attendence 

def get_Attendance_Per():    
        cursor.execute('''
        SELECT ROUND (
        100.0 * SUM (
            CASE 
            WHEN attendance_status = 'Attended'
            THEN 
            1
            ELSE 
            0
            END
        )/ count(*)
        ,1 )

        FROM participation

    ''')
        r=cursor.fetchone()
        return f"{r[0]} %"

# function returns values of first 4 cards in page

def get_reports_summary():    
        summary = (
            get_Volunteers_Number(),
            get_Activities_Number(),
            get_Total_Hours(),
            get_Attendance_Per()
            
        )
        return summary 

# function returns the top three most active volunteers and their total hours earned

def get_mostActive_volunteer ():    
        cursor.execute ('''
            SELECT username , total_hours FROM users WHERE role = 'volunteer' ORDER BY total_hours  DESC ''')
        return cursor.fetchmany(3)

# function returns summary of activities 

def activities_summary():
      cursor.execute('''
        SELECT activities.title , activities.status ,
        SUM (
                CASE 
                WHEN  participation.registration_status = 'Approved'
                THEN 1
                ELSE 0
                END
        ) AS registration_count,
        SUM (
                CASE 
                WHEN participation.attendance_status = 'Attended'
                THEN 1
                ELSE 0
                END
        ) AS attendance_count
        FROM activities 
        LEFT JOIN participation 
        ON activities.activity_id = participation.activity_id
        GROUP BY activities.activity_id

''') 
      return  cursor.fetchall()
               
        

print(get_reports_summary())  
print(get_mostActive_volunteer())      
print(activities_summary())