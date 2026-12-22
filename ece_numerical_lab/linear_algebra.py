import numpy as np


class LinearAlgebra:
    """Provides linear algebra operations for engineering calculations."""

    @staticmethod
    def solve_linear_system(A, b):
        """
        Solve system of linear equations Ax = b.
        """

        A = np.asarray(A)
        b = np.asarray(b)

        if not np.issubdtype(A.dtype, np.number):
            raise ValueError("\nA must contain numeric values.")

        if not np.issubdtype(b.dtype, np.number):
            raise ValueError("\nb must contain numeric values.")

        if A.ndim != 2 or A.shape[0] != A.shape[1]:
            raise ValueError("\nA must be a square matrix.")

        if b.ndim != 1 or b.shape[0] != A.shape[0]:
            raise ValueError("\nb must be a vector matching the size of A.")

        return np.linalg.solve(A, b)

    @staticmethod
    def calculate_determinant(A):
        """
        Calculates the determinant of a square matrix
        """

        A = np.asarray(A)

        if not np.issubdtype(A.dtype, np.number):
            raise ValueError("\nA must contain numeric values")

        if A.ndim != 2 or A.shape[0] != A.shape[1]:
            raise ValueError("\nA must be a square matrix")

        return np.linalg.det(A)

    @staticmethod
    def calculate_eigenvalues(A):
        """
        Calculates the eigenvalues of a square matrix
        """

        A = np.asarray(A)

        if not np.issubdtype(A.dtype, np.number):
            raise ValueError("\nA must contain numeric values")

        if A.ndim != 2 or A.shape[0] != A.shape[1]:
            raise ValueError("\nA must be a square matrix")

        return np.linalg.eigvals(A)

    @staticmethod
    def calculate_eigenvectors(A):
        """
        Calculates the eigenvalues and corresponding eigenvectors of a square matrix

        Returns:
        tuple(eigenvalues, eigenvectors)
        """

        A = np.asarray(A)

        if not np.issubdtype(A.dtype, np.number):
            raise ValueError("\nA must contain numeric values")

        if A.ndim != 2 or A.shape[0] != A.shape[1]:
            raise ValueError("\nA must be a square matrix")

        eigenvalues, eigenvectors = np.linalg.eig(A)

        return eigenvalues, eigenvectors

    @staticmethod
    def calculate_inverse(A):
        """
        Calculates the inverse of a non-singular square matrix
        """

        A = np.asarray(A)

        if not np.issubdtype(A.dtype, np.number):
            raise ValueError("\nA must contain numeric values")

        if A.ndim != 2 or A.shape[0] != A.shape[1]:
            raise ValueError("\nA must be a square matrix")

        return np.linalg.inv(A)

    @staticmethod
    def solve_least_squares(A,b):
        """
        Finds the least-squares solution of Ax=b
        """

        A = np.asarray(A)
        b = np.asarray(b)

        if not np.issubdtype(A.dtype, np.number):
            raise ValueError("\nA must contain numeric values")

        
        if not np.issubdtype(b.dtype, np.number):
            raise ValueError("\nb must contain numeric values")

        if A.ndim != 2:
            raise ValueError("\nA must be a 2d matrix")

        if b.ndim != 1 or b.shape[0] != A.shape[0]:
            raise ValueError("\nb must me a vector of same number of rows as of A")

        solution, residuals, rank, singular_values = np.linalg.lstsq(A,b,rcond=None)

        return solution