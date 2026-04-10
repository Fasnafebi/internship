s=input("enter a string:")
words=s.split()
result=""
for word in words:
    rev=""
    for ch in word:
        rev=ch+rev
    result+=rev+ " "
print(result.strip())
