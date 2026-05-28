a = int(input())
if(a>=0 and a<=100):
    if (a >= 91 and a <= 100):
        print("super smart")
    elif (a >= 81 and a >= 90):
        print("smart")
    elif (a >= 71 and a <= 80):
        print("smart enough")
    elif (a >= 61 and a <= 70):
        print("just smart")
    elif (a >= 36 and a <= 60):
        print("no smart")
    else:
        print("dump")
else:
   print("Invalid input")