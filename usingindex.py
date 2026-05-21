def fun(*a):
    i = 0
    s = 0
    while(i<len(a)):
        if(i%2==1):
            s += a[i]
        i += 1
    print(s)
fun(2,3,4,5,6,7,8,9,10,23)

#or
def fun(*a):
    print(sum(a[1::2]))
fun(2,3,4,5,6,7,8,9,10,23)