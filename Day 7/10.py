s=input("enter a string:")
result=""
for ch in s:
    if ch.islower():
        result+=ch.upper()
    else:
        result+=ch.lower()
print(result)