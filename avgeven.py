a = int(input())
b = int(input())
sum = 0
c = 0
for i in range(a,b+1):
    if(i%2==0):
        sum += i
        c += 1
avg = sum/c
print(f'{avg:.2f}')

#without condition

for i in range(a,b+1,2):
    sum += i
    c += 1
avg = sum/c
print(f'{avg:.2f}')

#if starting number is odd

if(a%2==1):
    a += 1
for i in range(a,b+1,2):
    sum += i
    c += 1
avg = sum/c
print(f'{avg:.2f}')