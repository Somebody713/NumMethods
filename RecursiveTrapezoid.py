import numpy as np
def f(x):
    return ((x**2-0.16))**0.5/x
def Recursive_Trapezoid(f,a,b,n):
    if n==1:
        return (f(a)+f(b))*(b-a)/2
    previous=Recursive_Trapezoid(f,a,b,n//2)
    h=(b-a)/n
    sum_new=0
    for k in range(1,n//2+1):
        x=a+(2*k-1)*h
        sum_new+=f(x)
    return previous/2+sum_new * h
def Trapezoid(f,a,b,n):
    h=(b-a)/n
    result=(f(a)+f(b))/2
    for i in range(1,n):
        result+=f(a+i*h)
    return result*h
def Romberg(f,a,b,n,true_Value=None):
    R=np.zeros((n,n))
    for i in range(n):
        intervals=2**i
        R[i,0]=Recursive_Trapezoid(f,a,b,intervals)
    for j in range(1,n):
        for i in range(j,n):
            R[i,j]=R[i,j-1]+(R[i,j-1]-R[i-1,j-1])/(4**j-1)
            Ea=R[i,j]-R[i,j-1]
            print(f'Approximate error: {Ea}')
    if true_Value is not None:
        Er=abs((true_Value-R[n-1,n-1])/true_Value)*100
        print(f'Relative error: {Er}%')
    print(R)
    
    return R[n-1,n-1]

a=1
b=2
Reverse=Recursive_Trapezoid(f,a,b,4)
print(f'Reverse: {Reverse}')    
Trap=Trapezoid(f,a,b,4)
print(f'Trap: {Trap}')
RombergForm=Romberg(f,a,b,4)
print(f'Romberg: {RombergForm}')
    