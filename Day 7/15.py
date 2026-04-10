lst=[1,2,3,4,1]
result=[]
for i in lst:
    if i not in result:
        result.append(i)
print (result)
