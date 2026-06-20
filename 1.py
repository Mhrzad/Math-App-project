import numpy as np
import sympy as sp
from scipy.interpolate import CubicSpline


x_vals = np.array([1, 2, 3, 4, 5, 6])
y_vals = np.array([1, 3, 5, 8, 5, 2])

x = sp.symbols('x')
n = len(x_vals)

L = []
for i in range(n):
    li = 1
    for j in range(n):
        if i != j:
            li *= (x - x_vals[j]) / (x_vals[i] - x_vals[j])
    L.append(li)

P = sum(y_vals[i] * L[i] for i in range(n))
P_simplified = sp.expand(P)

print("P(x) =", P_simplified)
print()


cs = CubicSpline(x_vals, y_vals, bc_type='natural')

print("CUBIC")

for i in range(n - 1):
    coeffs = cs.c[:, i]
    a, b, c, d = coeffs
    dx = x - x_vals[i]
    expr = a + b*dx + c*dx**2 + d*dx**3
    expr_simplified = sp.expand(expr)
    print(f"baze [{x_vals[i]}, {x_vals[i+1]}]:")
    print(f"  S_{i}(x) = {expr_simplified}")
    print()

