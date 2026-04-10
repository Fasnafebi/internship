s=input("enter a string:")
words=s.split()
result=[]
for word in words:
    if word not in result:
        result.append(word)
print (result)