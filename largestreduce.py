from functools import reduce
l =[1,2,3,6,7,8,9,10,11]
e = reduce(lambda x,y : x if x>y else y,l)
print(e)