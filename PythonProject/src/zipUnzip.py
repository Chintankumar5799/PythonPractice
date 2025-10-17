a=[1,2,5]
b=["tom","jerry","Bob"]
y=print(dict(zip(a,b)))

c=["91415432534","23534645654","45675475677"]

print(list(zip(a,b,c)))

x,y=zip(*(dict(zip(a,b))).items())
print(x,y)