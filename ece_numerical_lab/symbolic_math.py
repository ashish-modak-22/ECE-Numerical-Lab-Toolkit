import sympy as sp


class SymbolicMath:
    """
    Provides symbolic mathematical operations for engineering calculations.
    """

    @staticmethod
    def differentiate(expression, varibale):
        return sp.diff(expression, varibale)

    @staticmethod
    def integrate(expression, variable):
        return sp.integrate(expression, variable)

    @staticmethod
    def simplify(expression):
        return sp.simplify(expression)

    @staticmethod
    def expand(expression):
        return sp.expand(expression)

    @staticmethod
    def factor(expression):
        return sp.factor(expression)

    @staticmethod
    def solve_equation(expression, variable):
        return sp.solve(expression, variable)

    @staticmethod
    def solve_ode(equation,function):
        return sp.dsolve(equation,function)