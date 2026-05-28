a = int(input())
b = int(input())
n = input()
if(n=='+'):
    print(a+b)
elif(n=='-'):
    print(a-b)
elif(n=='*'):
    print(a*b)
elif(n=='/'):
    print(a/b)
elif(n=='//'):
    print(a//b)
elif(n=='**'):
    print(a**b)
else:
    print("invalid opertor")