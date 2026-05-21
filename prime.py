a = int(input())
def prime():
    fc = 0
    for i in range (1,a+1):
        if(a%i==0):
            fc += 1
    if(fc==2):
        print("prime")
    else:
        print("not a prime")
prime()