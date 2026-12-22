import numpy as np
from scipy.differentiate import derivative
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import interp1d



class NumericalAnalysis:
    """
    Provides numerical analysis operations for engineering calculations
    """

    @staticmethod
    def differentiate(function, x, tolerance=1e-10):
        """
        This function calculates the derivatives of a function x

        Parameters-----
           function: Function that will be differentiated
           x: Point at which the derivative is calculated
           tolerance: This is the absolute error tolerance for numerical differentiation

        This function returns an estimated derivative of the given mathematical function at point x
        """

        if not callable(function):
            raise TypeError("\nGiven function must be callable")

        if not np.isscalar(x) or not np.isfinite(x):
            raise ValueError("\nx must be scalar and finite")

        result = derivative(function, x, tolerances={"atol":tolerance})

        return float(result.df)

    @staticmethod
    def integrate(function, a, b):
        """
        This function calculates the integral of a given function over a specified interval using the numerical intgration method.

        Parameters----
           function: The mathematical function to be integrated
           a: Lower bound of the integration
           b: Upper bound of the integration

        This function returns an estimated value of the definite integral
        """

        if not callable(function):
            raise TypeError("\nFunction must be callable")

        if not np.isfinite(a) or not np.isfinite(b):
            raise ValueError("\nIntegration limits must be finite numbers")

        result, error = quad(function, a, b)

        return float(result)

    @staticmethod
    def interpolate(x, y, x_new, method="linear"):
        """
        Estimates the the unknown values using numerical interpolation

        Parameters----
          x: known data points along the x-axis
          y: corresponding known values along y axis
          x_new: points at which interpolated values are required
          method: Interpolation methods ---> 'linear', 'nearest', 'quadratic' and 'cubic'

        This function will return the interpolated values at the desired points
        """

        x = np.asarray(x, dtype=float)
        y = np.asarray(y, dtype=float)
        x_new = np.asarray(x_new, dtype=float)

        if x.ndim != 1 or y.ndim != 1:
            raise ValueError("\nx and y must be one dimensional arrays")

        if len(x) != len(y) or len(x) < 2:
            raise ValueError("\nx and y must have equal lenghts with at least two points")

        if not np.all(np.diff(x) > 0):
            raise ValueError("\nx values must be strictly increasing")

        if method not in ("linear", "nearest", "quadratic", "cubic"):
            raise ValueError("Unsupported interpolation method.")

        interpolation = interp1d(x,y,kind=method, bounds_error=True)

        return interpolation(x_new)

    @staticmethod
    def solve_ode(function, t_span, y0, t_eval=None, method="RK45"):
        """
        Solves an ordinary differential equation numerically

        Parameters----

          function: Function defining the differential equation. It must accept time t and state y as arguments

          t_span: Touple consisting of start and end points of the integration interval

          y0: Initial value of the dependent variable

          t_eval: Time points at which the solution is required.

          method: Numerical integration method

        Returns object containing the computed solution, evaluation points and solver information
        """

        if not callable(function):
            raise TypeError("\nFunction must be callable")

        if len(t_span) != 2:
            raise ValueError("\nt_span must contain exactly two values")

        if not np.all(np.isfinite(t_span)) or t_span[0] >= t_span[1]:
            raise ValueError("Invalid time interval.")

        result = solve_ivp(
            function,
            t_span,
            y0,
            t_eval=t_eval,
            method=method
        )

        if not result.success:
            raise RuntimeError(result.message)

        return result