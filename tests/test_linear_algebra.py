import numpy as np
import pytest
from ece_numerical_lab.linear_algebra import LinearAlgebra


la = LinearAlgebra()


def test_solve_linear_system():

    A = [[2, 1], [1, 3]]
    b = [5, 6]

    result = la.solve_linear_system(A,b)
    assert np.allclose(result,[1.8,1.4])


def test_calculate_determinant():

    A = [[2,1], [3,4]]

    result = la.calculate_determinant(A)
    assert result == pytest.approx(5.0)


def test_calculate_eigenvalues():

    A = [[4, 2], [1, 3]]

    result = la.calculate_eigenvalues(A)
    assert np.allclose(np.sort(result), [2,5])


def test_calculate_eigenvectors():

    A = np.array([[4, 2], [1, 3]])

    eigenvalues, eigenvectors = la.calculate_eigenvectors(A)
    assert np.allclose(A @ eigenvectors, eigenvectors * eigenvalues)


def test_calculate_inverse():
    A = np.array([[4, 7], [2, 6]])

    inverse = la.calculate_inverse(A)

    assert np.allclose(A @ inverse, np.eye(2))


def test_solve_least_squares():
    A = [[1, 1], [1, 2], [1, 3]]
    b = [2, 3, 5]

    result = la.solve_least_squares(A, b)

    assert np.allclose(result, [1 / 3, 1.5])


def test_invalid_vector_dimensions():

    A = [[1,2],[3,4]]
    b = [5,6,7]

    with pytest.raises(ValueError):
        la.solve_linear_system(A,b)


def test_invalid_matrix():

    A = [[1, 2, 3], [4, 5, 6]]

    with pytest.raises(ValueError):
        la.calculate_determinant(A)