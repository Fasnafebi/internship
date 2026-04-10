lst=[2,3,4,5,7]
target=7
result=[]
for i in range(len(lst)):
    for j in range(i+1,len(lst)):
        if lst[i]+lst[j]==target:
            result.append([lst[i],lst[j]])
print(result)