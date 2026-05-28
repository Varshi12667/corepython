from functools import reduce
l = ['.','J','o','i','n','(',')']
e = reduce(lambda x,y : x+y,l)
print(e)