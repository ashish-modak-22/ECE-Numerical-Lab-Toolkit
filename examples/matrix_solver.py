import numpy as np
from ece_numerical_lab import LinearAlgebra


def main():
    # Coefficient matrix
    A = np.array([
        [2, 1],
        [1, 3]
    ])

    # Constant vector
    b = np.array([5, 6])

    solution = LinearAlgebra.solve_linear_system(A, b)

    print("Linear System Solver")
    print("--------------------")
    print(f"Coefficient Matrix:\n{A}")
    print(f"Constant Vector: {b}")
    print(f"Solution: {solution}")
    print(f"x = {solution[0]:.2f}")
    print(f"y = {solution[1]:.2f}")


if __name__ == "__main__":
    main()
