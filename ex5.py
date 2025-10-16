def position(L, a):
    for i in range(len(L)):
        if L[i] == a:
            return i 
    return -1  
L = [5, 8, 3, 9]
a = 7
print(position(L, a))


