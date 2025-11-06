n=int(input("enter un nombre:"))
while n>=0:
    code=""
    if n == 0:
        code = ""
while n >0:
    r = n % 2
    n = n // 2
    if r == 0:
        code = "0" + code
    else:
        code = "1" + code
print(code)

