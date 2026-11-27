from math import cos, exp
from integrators import BaseIntegrator, RectangleIntegrator, TrapezoidIntegrator, SimpsonIntegrator


def new_func(x):
    return -0.5 if abs(x) <= 10**(-8) else (cos(x)-1)/x**2

rect=RectangleIntegrator(new_func, 0.0, 1.0)
trap=TrapezoidIntegrator(new_func, 0.0, 1.0)
simps=SimpsonIntegrator.from_dict(new_func, {'a': 0.0, 'b': 1.0})

for obj in rect, trap, simps:
    if obj.validate_bounds(obj.a, obj.b):
        print(obj.__str__())
        obj.adaptive_integrate(0.0001)
    else:
        print(f'Check integrating bounds for {obj.method_name}')

var10_func = lambda x: exp(-(x+1/x))

var10_rect=RectangleIntegrator(var10_func, 1.0, 2.0)
var10_trap=TrapezoidIntegrator(var10_func, 1.0, 2.0)
var10_simps=SimpsonIntegrator.from_dict(var10_func, {'a': 1.0, 'b': 2.0}) 

for obj in var10_rect, var10_trap, var10_simps:
    if obj.validate_bounds(obj.a, obj.b):
        print(obj.__str__())
        obj.adaptive_integrate(0.000001)
    else:
        print(f'Check integrating bounds for {obj.method_name}')