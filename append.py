#input=l=[[1,2],[3,4],[5,6]]
#output=k=[[1,2,5],[3,4,5],[5,6,5]]


l = [[1, 2], [3, 4], [5, 6]]
k = list(map(lambda x : x.append(5),l))
print(l)
print(k)

#(or)

l = [[1, 2], [3, 4], [5, 6]]
k = list(map(lambda x : x + [5],l))
print(l)
print(k)
