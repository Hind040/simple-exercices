def ho(L1, L2):
    for x in L1:
        if x in L2:
            return True
    return False
L1 = [1, 2, 3, 4]
L2 = [5, 6, 3, 8]
print(ho(L1, L2))  
L3 = [10, 20]
L4 = [30, 40]
print(ho(L3, L4))  





L1 = [1, 2, 3, 4]
L2 = [5, 6, 3, 8]
numlist = False
for x in L1:
   if x in L2:
       numlist = True
       break
print(numlist)
L3 = [10, 20] 
L4 = [30, 40]
numlist = False
for x in L3:
   if x in L4:
       numlist= True
       break
print(numlist)