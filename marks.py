M1 = 100
M2 = 79
M3 = 69

total = M1 + M2 + M3
average = total / 3

if average >= 80:
    print("Grade: A")
elif average >= 60:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")


#nested if
age=18
mark=90
if(age>=18):
    if(mark>=50):
        print("pass")
    else:
        print("Fail")
else:
    print("Age is not ")