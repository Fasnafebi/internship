data = input("enter something:")
try:
    value=int(data)
    print("data type:",type(value))
except ValueError:
    try:
        value=float(data)
        print("data type:",type(value))
    except ValueError:
        print("data type:",type(data))

