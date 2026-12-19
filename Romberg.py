import numpy as np
def f(x):
    return x**2
def Trapezoid(f,a,b,n):
    h=abs((a-b))/n
    
    result=(f(a)+f(b))/2
    
    for i in range(1,n):
        result+=f(a+i*h)
    return result*h
def Romberg(f,a,b,n):
    R=np.zeros((n,n))
    for i in range(n):
        intervals=2**i
        R[i,0]=Trapezoid(f,a,b,intervals)
    for j in range(1,n):
        for i in range(j,n):
            R[i,j]=R[i,j-1]+(R[i,j-1]-R[i-1,j-1])/(4**j-1)
    print(R)
    return R[n-1,n-1]
a=0
b=2
Best_App=Romberg(f,a,b,3)
print(f'Integral: {Best_App}')