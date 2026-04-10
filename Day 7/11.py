s=input("enter a string:")
result=""
for ch in s:
    if ch.lower() in "aeiou":
        result+="*"
    else:
        result+=ch
print (result)