a = int(input("Enter 1st value:"))
b = int(input("Enter 2nd value:"))
c = int(input("Enter 3rd value:"))
print(a)
print(b)
print(c)

if a>=b and a>=c:
    print("a is a biggest value")
elif b>=c and b>=a:
    print("b is an biggest value")
elif c>=b and c>=a:
    print("c is an biggest value")
else:
    print("end of the program")