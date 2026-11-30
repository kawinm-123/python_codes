a=10
b=10.5
c="python"
d=[10,20,30]
e={"name":"kawin","age":23}
f={1,2,3}
g=(10,20,30)


print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))
print(e,type(e))
print(f,type(f))
print(g,type(g))


sales=[12000,0,8500,15000,-200,9800]

total=0

for sale in sales:

    if sale<=0:
        print("Skipped invalid vale",sale)
        continue

    total+=sale

    print("Added",sale,"total",total)

    if total>30000:
        print("Target reached.Stoppedat",total)
    elif total==30000:
        print("Target reached.Stopped at",total)
    else:
        print("Target not reached. Total is",total)        




