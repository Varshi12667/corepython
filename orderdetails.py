count = 0 #global keyword
def order(*items,**details):
    print(f"details : {details}")
    print(f"Items: {items}")
    global count  # we using global keyword it can access the global variables to local variables
    count = count + 1
    print(f"total orders: {count}")
details={"name":"varshi","destination":"cvcorp"}
order("pizza","burger",**details)
order("pizza","burger",**details) #no.of times orders