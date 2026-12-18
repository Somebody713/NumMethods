import numpy as np

x=np.array([1,2,3])
y=np.array([2,5,10])

def Lagrange(x,y,xp):
    
    n=len(x)
    yp=0
    
    for i in range(n):
        L=1
        for j in range(n):
            if i!=j:
                L*=(xp-x[j])/(x[i]-x[j])
        yp+=y[i]*L
    return yp
xp=2.5
yp=Lagrange(x,y,xp)
print(f'Result: {yp}')