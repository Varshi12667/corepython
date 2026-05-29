n = int(input())
n1 = int(input())
if(n>n1):
    print("invalid")
else:
    b = 0
    for i in range (n,n1+1):
        if(i%11==0):
            print(i,end = " ")
            b = 1

    if(b==0):
        print("No numbers")