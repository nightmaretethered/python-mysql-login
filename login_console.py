
import mysql.connector
print("||    **WELCOME TO THIS APPLICATION**    ||")
while True:
    Choice = input("\n"+"Sign in or Sign up"+"\n")
    def Registeration():
        Want_Username = input("Enter the Username for the account"+"\n")
        Want_Password = input("Enter Password for the account"+"\n")
        Want_Age = int(input("Enter your age"+"\n"))
        Confirm_Password = input("Enter Confirmation Password for the account"+"\n")
        if Want_Password == Confirm_Password:    
            Connection = mysql.connector.connect(host = "localhost",user = "root",passwd = "<your_mysql_password_here>")
            Cursor = Connection.cursor()
            Cursor.execute("USE login;")
            sql = "INSERT INTO login_details (username, password, age_verification) VALUES (%s, %s, %s)"
            values = (Want_Username, Want_Password, Want_Age)
            Cursor.execute(sql, values)  
            Connection.commit()
            Cursor.close()
            Connection.close()
            print("Succesfully registered!")
        else:
            print("Error! Your confirmation password isnt correct"+"\n")  
    def Read_DataBase(Username,Password):
        Checking = 0
        Connection = mysql.connector.connect(host = "localhost",user = "root",passwd = "<your_mysql_password_here>")
        Cursor = Connection.cursor()
        Cursor.execute("USE login;")
        Cursor.execute("SELECT Username FROM login_details;")
        Data = Cursor.fetchall()
        for i in Data:
            if Username == i[0]:
                print("\n"+"Username found!")
                Cursor.execute("SELECT Password from login_details;")
                Data1 = Cursor.fetchall()
                for j in Data1:
                    if Password == j[0]:
                        print("Successfully logined in!")
                        Checking = 1
                        break
                    elif Password != j[0]:
                        if Checking != 1:
                            Checking = 3
                if Checking == 3:
                    print("Password is incorrect"+"\n")
                    Yes_Or_No = input("Would you like to register?"+"\n")
                    if Yes_Or_No.lower() == "yes" or Yes_Or_No.lower() == "y":
                        Registeration()
                    else:
                        print("************************************************")
                        print("Error in signing in"+"\n")
            else:
                Checking = 4
        if Checking == 4:
            print("No username found.")
        Checking = 0
        Cursor.close()
        Connection.close()
    if Choice.lower() == "sign in":
        print("************************************************")
        Username = input("What is your username?"+"\n")
        Password = input("What is your password?"+"\n")
        Read_DataBase(Username,Password)
    elif Choice.lower() == "sign up":
        Registeration()
    else:
        print("Type in Sign in or Sign up.")
