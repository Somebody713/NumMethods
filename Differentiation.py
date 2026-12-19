def f(x):
    return -0.1*x**4-0.15*x**3-0.5*x**2-0.25*x+1.2
def Forward(x,h):
    return (f(x+h)-f(x))/h
def Backward(x,h):
    return (f(x)-f(x-h))/h
def Central(x,h):
    return (f(x+h)-f(x-h))/(2*h)
x=0.5
h1=0.5
h2=0.25
r1=Forward(x,h1)
r2=Backward(x,h1)
r3=Central(x,h1)
print(f'Forward: {r1} | Backward: {r2} | Central: {r3}')
r1=Forward(x,h2)
r2=Backward(x,h2)
r3=Central(x,h2)
print(f'Forward: {r1} | Backward: {r2} | Central: {r3}')