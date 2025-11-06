L = ["Python", "Java", "C ++", "C #", "VB.Net", "Javascript"]
R = [L[i] for i in range(len(L)) if i % 2 == 0]
E = [L[i] for i in range(len(L)) if i % 2!=0]
print(R)
print(E)