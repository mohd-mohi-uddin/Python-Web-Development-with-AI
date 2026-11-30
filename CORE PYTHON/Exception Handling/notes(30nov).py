a = int(input(":"))
b = int(input(":"))

try:
    print(a/b)
except Exception as e:
    print(e)
else:
    print("no exception occured")
finally:
    print("program executed")