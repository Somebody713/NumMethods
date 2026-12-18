import numpy as np
import matplotlib.pyplot as plt

def Lagrange(x,y,xp):
    yp=0
    n=len(x)
    for i in range (n):
        L=1
        for j in range(n):
            if i!=j:
                L*=(xp-x[j])/(x[i]-x[j])
        yp+=L*y[i]
    return yp
x=np.array([0,1,2])
y=np.array([2,1,6])
xx=np.linspace(0,2,100)
yy=[Lagrange(x,y,t) for t in (xx)]

plt.plot(xx,yy,color='blue',label="Lagrange interpolation")
plt.axhline(color="black")
plt.axvline(color='black')
plt.grid(True)
plt.scatter(x,y,color="Red")
plt.show()