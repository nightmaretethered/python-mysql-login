import tkinter as tk
import mysql.connector
root = tk.Tk()
AdminB = True
def get_credentials():
    global Checking_Label
    global Username_Text
    global PassWord_Text
    Username = Username_Text.get("1.0", tk.END).strip()
    Password = PassWord_Text.get("1.0", tk.END).strip()
    print("Username:", Username)
    print("Password:", Password)
    if Username != "" and Password != "":
        Checking_Label.place(x=100,y=200)
        Connection = mysql.connector.connect(host = "localhost",user = "root",passwd = "<your_mysql_password_here>")
        Cursor = Connection.cursor()
        Cursor.execute("USE login;")
        Cursor.execute("SELECT * FROM login_details;")
        Data = Cursor.fetchall()
        for i,j in Data:
            print(i, " ",j)
            print(Username == i)
            print(Password == j)
            if Username == i and Password == j:
                Checking_Label.config(text="Successfully Logged In!")
                break
            elif Username != i or Password != j:
                Checking_Label.config(text="Username and Password are incorrect..")
        Username_Text.delete("1.0", tk.END)
        PassWord_Text.delete("1.0", tk.END)
        Cursor.close()
        Connection.close()

def Registeration():
    global Checking_Label
    Want_Username = Username_Text.get("1.0", tk.END).strip()
    Want_Password = PassWord_Text.get("1.0", tk.END).strip() 
    print(Want_Password) 
    if Want_Password != "" and Want_Username != "":
        Checking_Label.place(x=100,y=200)
        Connection = mysql.connector.connect(host = "localhost",user = "root",passwd = "<your_mysql_password_here>")
        Cursor = Connection.cursor()
        Cursor.execute("USE login;")
        sql = "INSERT INTO login_details (Username, Password) VALUES (%s, %s)"
        values = (Want_Username, Want_Password)
        Cursor.execute(sql, values)  
        Connection.commit()
        Cursor.close()
        Connection.close()
        Checking_Label.config(text="Successfully Registered!")
        Username_Text.delete("1.0", tk.END)
        PassWord_Text.delete("1.0", tk.END)

def Delete_UP_credentials(CPassWord_Text, CUsername_Text, CChecking_Label):
    Username = CUsername_Text.get("1.0", tk.END).strip()
    Password = CPassWord_Text.get("1.0", tk.END).strip()
    Checking = 0
    print(Username)
    print(Password)
    if Username != "" and Password != "":
        CChecking_Label.place(x=700,y=160)
        Connection = mysql.connector.connect(host = "localhost",user = "root",passwd = "<your_mysql_password_here>")
        Cursor = Connection.cursor()
        Cursor.execute("USE login;")
        Cursor.execute("SELECT * FROM login_details;")
        Data = Cursor.fetchall()
        for i,j in Data:
            print(i, " ",j)
            if Username == i and Password == j:
                CChecking_Label.config(text="Successfully Deleted!")
                sql = "DELETE FROM login_details WHERE Password = %s AND Username = %s"
                values = Password,Username
                print(sql, values)
                Cursor.execute(sql, values)
                break
            elif Username != i or Password != j:
                CChecking_Label.config(text="Details incorrect..")
        CUsername_Text.delete("1.0", tk.END)
        CPassWord_Text.delete("1.0", tk.END)
        Connection.commit()
        Cursor.close()
        Connection.close()

def Change_UP_credentials(CPassWord_Text,CUsername_Text,CChecking_Label):
     Username = CUsername_Text.get("1.0", tk.END).strip()
     print(Username)
     Password = CPassWord_Text.get("1.0", tk.END).strip()
     Checking = 0
     if Username != "" and Password != "":
        CChecking_Label.place(x=700,y=160)
        Connection = mysql.connector.connect(host = "localhost",user = "root",passwd = "<your_mysql_password_here>")
        Cursor = Connection.cursor()
        Cursor.execute("USE login;")
        Cursor.execute("SELECT * FROM login_details;")
        Data = Cursor.fetchall()
        for i,j in Data:
            if Username == i and Password == j:
                CChecking_Label.config(text="Nothing Changed!")
                break
            elif Password == j and Username != i:
                CChecking_Label.config(text="Username changed!")
                sql = "UPDATE login_details SET Username = %s WHERE Password = %s;"
                values = (Username,Password)
                Cursor.execute(sql,values)
            elif Username == i and Password != j:
                CChecking_Label.config(text="Password changed")
                sql = "UPDATE login_details SET Password = %s WHERE Username = %s;"
                values = (Password,Username)
                Cursor.execute(sql,values)
        CUsername_Text.delete("1.0", tk.END)
        CPassWord_Text.delete("1.0", tk.END)
        Connection.commit()
        Cursor.close()
        Connection.close()
def Admin_Control_Panel():
    global Admin
    global AdminB
    if AdminB == True:
        AdminB = False
        root.geometry("900x250")
        Admin.config(text="Close Admin Control Panel")
    elif AdminB == False:
        AdminB = True
        Admin.config(text="Open Admin Control Panel")
        root.geometry("400x250")



root.configure(bg="#0d0d0d")
root.resizable(False,False)
root.geometry("400x250")
root.title("LOGIN")

Sign = tk.Label(root, text="LOGIN PAGE", font=('ARIAL BOLD', 14),bg="#262626",fg="#FFFFFF")
Sign.place(x=142, y=30)

Username = tk.Label(root, text="Username :", font=('Incised901 BT', 12, 'bold'),bg="#262626",fg="#FFFFFF")
Username.place(x=20, y=80)
Username_Text = tk.Text(root, height=1, width=20, font=('Incised901 BT', 10))
Username_Text.place(x=135, y=83)

Password = tk.Label(root, text="Password :", font=('Incised901 BT', 12, 'bold'),bg="#262626",fg="#FFFFFF")
Password.place(x=20, y=120)
PassWord_Text = tk.Text(root, height=1, width=20, font=('Incised901 BT', 10))
PassWord_Text.place(x=135, y=123)

Submit = tk.Button(root, text="Submit", command=get_credentials,font=('Incised901 BT', 8, 'bold'),bg="#262626",fg="#FFFFFF")
Submit.place(x=20, y=200)

Checking_Label = tk.Label(root,font=('Incised901 BT', 8, 'bold'),bg="#262626",fg="#FFFFFF")

Register = tk.Button(root,text="Can't login? Register Here.",command = Registeration,font=('Incised901 BT', 8, 'bold'),bg="#262626",fg="#FFFFFF")
Register.place(x=20,y=160)

Admin = tk.Button(root,text="Open Admin Control Panel",command = Admin_Control_Panel,font=('Incised901 BT', 8, 'bold'),bg="#262626",fg="#FFFFFF")
Admin.place(x=200,y=160)

Sign = tk.Label(root, text="CONFIGURE DETAILS", font=('ARIAL BOLD', 14),bg="#262626",fg="#FFFFFF")
Sign.place(x=550, y=30)

CUsername = tk.Label(root, text="Username :", font=('Incised901 BT', 12, 'bold'),bg="#262626",fg="#FFFFFF")
CUsername.place(x=500, y=80)
CUsername_Text = tk.Text(root, height=1, width=20, font=('Incised901 BT', 10))
CUsername_Text.place(x=610, y=83)

CChecking_Label = tk.Label(root,font=('Incised901 BT', 8, 'bold'),bg="#262626",fg="#FFFFFF")

CPassword = tk.Label(root, text="Password :", font=('Incised901 BT', 12, 'bold'),bg="#262626",fg="#FFFFFF")
CPassword.place(x=500, y=120)

CPassWord_Text = tk.Text(root, height=1, width=20, font=('Incised901 BT', 10))
CPassWord_Text.place(x=610, y=123)

Delete_UP = tk.Button(root, text="Delete Username and Password", command= lambda :Delete_UP_credentials(CPassWord_Text, CUsername_Text, CChecking_Label),font=('Incised901 BT', 8, 'bold'),bg="#262626",fg="#FFFFFF")
Delete_UP.place(x=500, y=160)

Change_UP = tk.Button(root, text="Change Username or Password", command= lambda :Change_UP_credentials(CPassWord_Text, CUsername_Text, CChecking_Label),font=('Incised901 BT', 8, 'bold'),bg="#262626",fg="#FFFFFF")
Change_UP.place(x=500,y=200)
root.mainloop()