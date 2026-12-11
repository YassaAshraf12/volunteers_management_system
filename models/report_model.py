from database.db_manager import db,cur
# function returns total number of volunteers

def get_Volunteers_Number():
        cur.execute('''
        SELECT COUNT(*) FROM users WHERE role = 'volunteer' 
                        ''')
        r= cur.fetchone()
        return r[0]    

# function returns total number of activities

def get_Activities_Number():    
        cur.execute('''
        SELECT COUNT (*) FROM activities
    ''')
        r=cur.fetchone()
        return r[0]
        
# function returns total number of earned hours        

def get_Total_Hours( ):
        cur.execute('''
        SELECT SUM(hours_earned) FROM participation WHERE attendance_status = 'Attended'
    ''')
        r=cur.fetchone()
        return r[0] or 0.0

# function returns the general percentage of activities' attendence 

def get_Attendance_Per():    
        cur.execute('''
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
        r=cur.fetchone()
        return f"{r[0] or 0.0 } %" 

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
        cur.execute ('''
            SELECT username , total_hours FROM users WHERE role = 'volunteer' ORDER BY total_hours  DESC ''')
        return cur.fetchmany(3)

# function returns summary of activities 

def activities_summary():
      cur.execute('''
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
      return  cur.fetchall()
               
        
if __name__ == "__main__":
        print(get_reports_summary())  
        print(get_mostActive_volunteer())      
        print(activities_summary())