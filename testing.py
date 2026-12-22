
import numpy as np

from ece_numerical_lab.numerical_analysis import NumericalAnalysis


# ==========================================
# 1. NUMERICAL DIFFERENTIATION
# ==========================================

f = lambda x: x**2 + 3*x + 2

result = NumericalAnalysis.differentiate(f, 2.0)

print("Polynomial derivative:", result)
print("Expected:", 7.0)


# ==========================================
# 2. NUMERICAL INTEGRATION
# ==========================================

f = lambda x: x**2

result = NumericalAnalysis.integrate(f, 0, 3)

print("\nPolynomial integral:", result)
print("Expected:", 9.0)


# ==========================================
# 3. NUMERICAL INTERPOLATION
# ==========================================

x = [0, 1, 2, 3]
y = [0, 10, 20, 30]

result = NumericalAnalysis.interpolate(x, y, [0.5, 1.5, 2.5])

print("\nLinear interpolation:", result)
print("Expected:", [5.0, 15.0, 25.0])


# ==========================================
# 4. ORDINARY DIFFERENTIAL EQUATION SOLVING
# ==========================================

# Differential equation: dy/dt = -2y
# Initial condition: y(0) = 1
# Exact solution: y(t) = exp(-2t)

def differential_equation(t, y):
    return -2 * y


t_points = np.linspace(0, 2, 5)

result = NumericalAnalysis.solve_ode(
    function=differential_equation,
    t_span=(0, 2),
    y0=[1],
    t_eval=t_points
)

print("\nODE solution:")
print("Time points:", result.t)
print("Numerical solution:", result.y[0])

print("Exact solution:", np.exp(-2 * result.t))
