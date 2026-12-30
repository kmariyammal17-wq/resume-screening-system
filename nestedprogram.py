#nested if statement
mark = 85

if mark >= 50:
    print("Pass")

    if mark >= 80:
        print("Grade A")
    else:
        print("Grade B")

else:
    print("Fail")

#login system
username = "admin"
password = "1234"

if username == "admin":
    print("Username Correct")

    if password == "1234":
        print("Login Successful")
    else:
        print("Wrong Password")

else:
    print("Wrong Username")
    

#nestedforloop
#numers
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)

#star symbol
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()