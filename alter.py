def fun(*a):
    i=0;c = 0;s=0
    while(i<len(a)):
        if(c%2==1):
            s += a[i]
        i += 1
        c += 1
    print(s)
fun(2,3,4,5,6,7,8,9,10)