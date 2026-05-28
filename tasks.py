a = int(input())
if(a<100 or a>1000):
    print("wrong number")
else:
    if(a%2==0):
        b = a%3
        print(b)
    else:
        c = a%2
        print(c)