"""Finite algebraic and geometric diagnostics only."""
from math import cosh,sinh,tanh,isclose,exp
for t in (0.01,0.4,1.,3.):
    for b in (0.,0.2,1.,2.,5.):
        cot = 1/tanh(t)
        h = 2*b*tanh(t)
        hp = 2*b/(cosh(t)**2)
        assert isclose(2*h+2/tanh(2*t),cot+(4*b+1)*tanh(t))
        assert isclose(hp+h*h+2*h/tanh(2*t)+1+4*b*b/(cosh(t)**2),(1+2*b)**2)
for h in (1,2,5):
    for r in (5,9,12,20):
        ratio = sum(exp(-h*t)*sinh(t)**h for t in range(1,r))/r
        assert (1-1/r)*((1-exp(-2))/2)**h <= ratio <= 2**(-h)
for n in range(2,20):
    for z in (0.2,0.75,0.98):
        assert sum(z**(j-n)/j for j in range(n,n+5000)) <= sum(z**j/(j+1) for j in range(5000))
print("Jacobi substitution, critical shell weights and trace bounds passed.")
