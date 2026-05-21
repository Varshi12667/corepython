
def fun(*a):
    i=0;s=0
    while(i<len(a)):
        if(a[i]%2==0):
            s += a[i]
        i += 1
    print(s)
fun(2,3,4,5,6,7,8,8)
