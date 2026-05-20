import sqlite3
import hashlib
import random as r
import string as s
import datetime
dt = datetime.datetime.now()
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute(
    "CREATE TABLE users (id INTEGER, username TEXT, password TEXT)"
)
username = input("Enter your username: ")
password = input("Enter your Password: ")
a = 0
b = 0
c = 0
d = 0
f = 0
g = ""
if not password[0].isalpha():
    print("Start with an alphabet")
    exit()
for i in password:
    if i != g:
        g = i
    else:
        print("Repeated characters are not allowed")
        exit()
for i in password:

    if i == ' ':
        print("Invalid password (Password should not contain spaces)")
        exit()

    if i.isupper():
        a = 1

    elif i.islower():
        b = 1

    elif i.isdigit():
        c = 1

    else:
        d = 1

f = len(password)
if a == 1 and b == 1 and c == 1 and d == 1 and f >= 8:
    print("Strong Password")
elif a == 0 and b == 1 and c == 1 and d == 1 and f >= 8:
    print("Weak password (missing uppercase letters)")
    exit()
elif b == 0 and a == 1 and c == 1 and d == 1 and f >= 8:
    print("Weak password (missing lowercase letters)")
    exit()
elif c == 0 and a == 1 and b == 1 and d == 1 and f >= 8:
    print("Weak password (missing digits)")
    exit()
elif d == 0 and a == 1 and b == 1 and c == 1 and f >= 8:
    print("Weak password (missing special characters)")
    exit()
elif f < 8:
    print("Weak password (too short)")
    exit()
hashed_password = hashlib.sha256(password.encode()).hexdigest()
cursor.execute(
    "INSERT INTO users VALUES (1, ?, ?)",
    (username, hashed_password)
)
conn.commit()
name = input("Enter username: ")
pwd = input("Enter password: ")
hashed_pwd = hashlib.sha256(pwd.encode()).hexdigest()
if cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?",(name, hashed_pwd)).fetchone():
    z = 0
else:
    z = 1
p = 0
sum = 0
cap = ""

c = s.digits

for i in range(2):
    cap = cap + r.choice(c)

print(cap[0], "+", cap[1], "= :")

sum = int(cap[0]) + int(cap[1])

for i in range(3):

    captcha = input("Enter your captcha: ")

    if sum == int(captcha) and z == 0:

        print("Login Successful")

        with open("loginformation.txt", "w") as file:

            file.write(
                f"Username: {name}\n"
                f"Login Time: {dt}"
            )

        break

    else:

        print("Wrong captcha")
        p = p + 1
if p >= 3:

    print("Enter new captcha:")

    cap = ""

    for i in range(2):
        cap = cap + r.choice(c)

    print(cap[0], "+", cap[1], "= :")

    sum = int(cap[0]) + int(cap[1])

    print("Login Again")
    print("-----")

    name = input("Enter your username: ")
    pwd = input("Enter your password: ")

    hashed_pwd = hashlib.sha256(pwd.encode()).hexdigest()

    if cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (name, hashed_pwd)
    ).fetchone():

        for i in range(3):

            captcha = input("Enter your captcha: ")

            if sum == int(captcha):

                print("Login Successful")

                with open("loginformation.txt", "a") as file:

                    file.write(
                        f"\nUsername: {name}\n"
                        f"Login Time: {dt}\n"
                    )

                break

            else:
                print("Wrong captcha")

    else:
        print("Login Failed")