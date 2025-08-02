t =(1,2,"python",1.65,3,45)


print(type(t))

print(t.count(1))

print(t.index("python"))

l = list(t)
print(l)

l.extend([600,800,900])
t1 = tuple(l)

print(t1)

