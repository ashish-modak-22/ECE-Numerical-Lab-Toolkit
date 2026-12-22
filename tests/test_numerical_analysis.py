import numpy as np
import pytest
from ece_numerical_lab.numerical_analysis import NumericalAnalysis



def test_differentiate_polynomial():
    """Test differentiation of a polynomial function."""

    function = lambda x: x**2 + 3*x + 2

    result = NumericalAnalysis.differentiate(function, 2.0)

    assert result == pytest.approx(7.0, abs=1e-6)


def test_differentiate_trigonometric():
    """Test differentiation of a trigonometric function."""

    result = NumericalAnalysis.differentiate(np.sin, 0.0)

    assert result == pytest.approx(1.0, abs=1e-6)



def test_integrate_polynomial():
    """Test integration of a polynomial function."""

    function = lambda x: x**2

    result = NumericalAnalysis.integrate(function, 0, 3)

    assert result == pytest.approx(9.0)


def test_integrate_trigonometric():
    """Test integration of a trigonometric function."""

    result = NumericalAnalysis.integrate(np.sin, 0, np.pi)

    assert result == pytest.approx(2.0)



def test_linear_interpolation():
    """Test linear interpolation."""

    x = [0, 1, 2, 3]
    y = [0, 10, 20, 30]

    result = NumericalAnalysis.interpolate(x, y, [0.5, 1.5, 2.5])

    assert np.allclose(result, [5, 15, 25])


def test_cubic_interpolation():
    """Test cubic interpolation."""

    x = [0, 1, 2, 3]
    y = [0, 1, 8, 27]

    result = NumericalAnalysis.interpolate(x, y, [1.5], method="cubic")

    assert np.allclose(result, [3.375])



def test_solve_ode():
    """Test numerical solution of an ordinary differential equation."""

    def differential_equation(t, y):
        return -2 * y

    t_points = np.linspace(0, 2, 5)

    result = NumericalAnalysis.solve_ode(
        differential_equation,
        (0, 2),
        [1],
        t_eval=t_points
    )

    expected = np.exp(-2 * t_points)

    assert result.success
    assert np.allclose(result.t, t_points)
    assert np.allclose(result.y[0], expected, rtol=1e-3, atol=5e-5)
