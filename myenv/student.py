from dbConn import Connection

def add_student():
    conn = Connection()

    if conn is None:
        print("Error while connecting database")

    else :
         curr = conn.cursor()

         name = input("enter the student name : ")
         age = int(input("enter the student age : "))  

         curr.execute("insert into students(name,age) values (%s, %s)", (name,age))
         conn.commit()

         print(f"Student {name} is inserted successfully");
         print("Name ",name )
         print("Age ",age )
         curr.close()  


def get_student():
    conn = Connection()

    if conn is None:
        print("Error while connecting database")     
    else:
        curr = conn.cursor()
        curr.execute("select * from students")
        records = curr.fetchall()
        conn.commit()
        if len(records) == 0:
            print("No record found")
        else:
            for i in records:
                print(i)    
        curr.close()