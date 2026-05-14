a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
b=[]
for i in a:
    if i%3==0 and i%5==0:
        b.append("fizbuzz")
    elif i%3==0:
        b.append("fizz")
    elif i%5==0:
        b.append("buzz")
    else:
        b.append(str(i))
print(b)