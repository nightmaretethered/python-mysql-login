# Python + MySQL Login System

My Class 12 Computer Science project: a login and account system that connects Python to a MySQL database. I wrote all of it myself, without AI.

There are two versions:

| File | What it is |
| --- | --- |
| `login_console.py` | Terminal app. **Sign up** asks for a username, password, password confirmation and age, then inserts the account with a parameterised `INSERT`. **Sign in** looks the username up, checks the password, and offers to register you if the password is wrong. |
| `login_gui.py` | Tkinter desktop app with the same sign-in and registration, plus an **Admin Control Panel** that can change a username or password (`UPDATE`) or delete an account (`DELETE`). |

## How it works

```
Python (mysql.connector)  ──►  MySQL database "login"  ──►  table "login_details"
   sign up   → INSERT INTO login_details ... VALUES (%s, %s, ...)
   sign in   → SELECT ... then compare username + password
   admin     → UPDATE / DELETE ... WHERE ... = %s
```

Queries that take user input use `%s` placeholders, so the values are passed separately from the SQL text.

## Run it

1. Install MySQL and the connector: `pip install mysql-connector-python`
2. Run `schema.sql` in MySQL to create the `login` database and table (pick the table block for the version you want to run).
3. In the `.py` file, replace `<your_mysql_password_here>` with your own MySQL root password.
4. Start it with `python login_gui.py` or `python login_console.py`.

## What I'd change today

This was a school project, so passwords are stored as plain text and the database password sits in the code. A production version would hash passwords (e.g. with bcrypt), read the database password from an environment variable, and add a unique constraint on the username.

## Tech
Python · MySQL · mysql-connector-python · Tkinter
