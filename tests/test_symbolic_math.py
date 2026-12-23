
import sympy as sp

from ece_numerical_lab.symbolic_math import SymbolicMath


x = sp.Symbol("x")


def test_differentiate():
    expression = x**3 + 2*x**2 + 5*x + 7

    result = SymbolicMath.differentiate(expression, x)

    assert result == 3*x**2 + 4*x + 5


def test_integrate():
    expression = 3*x**2 + 4*x + 5

    result = SymbolicMath.integrate(expression, x)

    expected = x**3 + 2*x**2 + 5*x

    assert sp.diff(result, x) == sp.diff(expected, x)


def test_simplify():
    expression = (x**2 - 1) / (x - 1)

    result = SymbolicMath.simplify(expression)

    assert result == x + 1


def test_expand():
    expression = (x + 2) * (x + 3)

    result = SymbolicMath.expand(expression)

    assert result == x**2 + 5*x + 6


def test_factor():
    expression = x**2 + 5*x + 6

    result = SymbolicMath.factor(expression)

    assert sp.expand(result) == expression


def test_solve_equation():
    expression = x**2 - 5*x + 6

    result = SymbolicMath.solve_equation(expression, x)

    assert result == [2, 3]


def test_solve_ode():
    y = sp.Function("y")

    equation = sp.diff(y(x), x) - 2*y(x)

    result = SymbolicMath.solve_ode(equation, y(x))

    assert sp.checkodesol(equation, result, y(x))[0]
