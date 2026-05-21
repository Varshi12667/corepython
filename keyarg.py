def fun2(a,b,c,d):
    print(a,b,c,d)
def fun(**b):
    print(b)
    fun2(**b)
    #print(**b) packing the variables but it can't take unpcking keys
fun(a=50,b=79,c=67,d=65)