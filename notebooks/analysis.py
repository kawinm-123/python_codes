%timeit [x**2 for x in range(1000)]
def square_loop():
    res=[]
    for x in range(1000):
        res.append(x**2)
    return res 
%timeit square_loop()       
