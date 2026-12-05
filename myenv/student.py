from dbConn import Connection

def add_student():
    conn = Connection()

    if conn is None:
        print("Error while connecting database")

    else :
         curr = conn.cursor()

         name = input("enter the student name : ")
         age = int(input("enter the student age : "))  
         phone = int(input("enter the student phone : "))  

         curr.execute("insert into students(name,age,phone) values (%s, %s, %s)", (name,age,phone))
         conn.commit()

         print(f"Student {name} is inserted successfully");
         print("Name ",name )
         print("Age ",age )
         print("phone ",phone )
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


def update_student():
    conn = Connection()

    if conn is None:
        print("Error while connecting database")    
    else:
        curr = conn.cursor()    
        print("do you want to update any record ? ")
        choice = input("answer with yes or no : ")
        if choice == "no":
            return
        else:
            phone = int(input("enter the phone number to find the record : "))
            curr.execute("select * from students where phone = (%s);", (phone,));
            data = curr.fetchall();
            if len(data) == 0:
                print(f"No data found with this {phone} phone number");
            else:
                print("fill the below details : ")
                new_name = input("enter the new name : ")
                new_age = int(input("enter the new age : "))
                new_phone = int(input("enter the new phone : "))

                curr.execute("update students set name = (%s), age = (%s) where phone = (%s);",(new_name,new_age,phone))

        conn.commit()
        print("your data is updated successfully")
        print("Name : ", new_name)
        print("Age : ", new_age)
        print("Phone : ", new_phone)
        curr.close()


def delete_student():
    conn = Connection()

    if conn is None:
        print("Error while connecting database")     
    else:
        curr = conn.cursor()
        print("do you want to delete some records ?")
        choice = input("answer with yes or no : ")
        if choice == "no":
            return
        else:
            phone = int(input("enter the phone number : "))
            curr.execute("delete  from students where phone = (%s)", (phone,))
            print("record deleted successfully")
        conn.commit()
        curr.close()
