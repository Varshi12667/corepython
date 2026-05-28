from functools import reduce
l = [0,22,35,23]
e = list(map(lambda x : int(x * 9/5) + 32 ,l))
f = list(filter(lambda x : x%3==0 , e))
g = reduce(lambda x,y : x+y,f,0) 
print(e)
print(f)
print(g)