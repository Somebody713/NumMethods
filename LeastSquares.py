import numpy as np
import matplotlib.pyplot as plt

def f1(x,a,b,c):
    return a*np.cos(x)+b*np.exp(x)+c
def f2(x,a,b,c,d):
    return a*x**3+b*x**2+c*x+d
def f3(x,a,b,c):
    return a+b*np.sin(x)+c*x**3
def Find_Parametrs(x,y):
    A=np.array([
        [np.sum(np.cos(x)),np.sum(np.exp(x)),len(x)],
        [np.sum(np.exp(x)*np.cos(x)),np.sum(np.exp(2*x)),np.sum(np.exp(x))],
        [np.sum(np.cos(x)**2),np.sum(np.exp(x)*np.cos(x)),np.sum(np.cos(x))]
    ])
    B=np.array([np.sum(y),np.sum(y*np.exp(x)),np.sum(y*np.cos(x))])
    params=np.linalg.solve(A,B)
    return params
def Find_Parametrs2(x,y):
    A=np.array([
        [np.sum(x**6),np.sum(x**5),np.sum(x**4),np.sum(x**3)],
        [np.sum(x**5),np.sum(x**4),np.sum(x**3),np.sum(x**2)],
        [np.sum(x**4),np.sum(x**3),np.sum(x**2),np.sum(x)],
        [np.sum(x**3),np.sum(x**2),np.sum(x),len(x)]
    ])
    B=np.array([np.sum(y*x**3),np.sum(y*x**2),np.sum(y*x),np.sum(y)])
    params=np.linalg.solve(A,B)
    return params
def Find_Parametrs3(x,y):
    A=np.array([
        [len(x),np.sum(np.sin(x)),np.sum(x**3)],
        [np.sum(np.sin(x)),np.sum(np.sin(x)**2),np.sum(x**3*np.sin(x))],
        [np.sum(x**3),np.sum(x**3*np.sin(x)),np.sum(x**6)]
    ])
    B=np.array([np.sum(y),np.sum(y*np.sin(x)),np.sum(y*x**3)])
    params=np.linalg.solve(A,B)
    return params
def Residuals(f,x,y,params):
    return np.sum((f(x,*params)-y)**2)
x = np.array([-3, -2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 2.5])
y = np.array([-1, -0.7, 0.2, 1.5, 2.1, 3.2, 3.5, 3.6, 3.3, 3.6, 4.2, 5.7])
Root=1.2
params1=Find_Parametrs(x,y)
params2=Find_Parametrs2(x,y)
params3=Find_Parametrs3(x,y)
Residual1=Residuals(f1,x,y,params1)
Residual2=Residuals(f2,x,y,params2)
Residual3=Residuals(f3,x,y,params3)

print(params1)
print(Residual1)
print(f1(Root,*params1))
print(params2)
print(Residual2)
print(f2(Root,*params2))
print(params3)
print(Residual3)
print(f3(Root,*params3))
xx=np.linspace(min(x),max(x),100)
yy1=[f1(t,*params1) for t in xx]
yy2=[f2(t,*params2) for t in xx]
yy3=[f3(t,*params3) for t in xx]
plt.plot(xx,yy1,color='green')
plt.plot(xx,yy2,color='grey')
plt.plot(xx,yy3,color='blue')
plt.scatter(x,y,color='red')
plt.axvline(color='black')
plt.axhline(color='black')
plt.grid(True)
plt.show()
