n=int(input("rows="))
for row in range(n):
    for col in range(row+1):
        print("*", end=" ")
    print()

rect=int(input("rows of rect= "))
for row in range(rect):
    for col in range(rect):
        print("$", end=" ")
    print()

m=int(input("rows: "))
number=1
for i in range(1,m+1):
    for j in range(1, i+1):
        print(number,end=" ")
        number=number+1
    print()

n=5
for i in range(n):
    print(" " * (n-i-1)+ "*" * (2*i+1))