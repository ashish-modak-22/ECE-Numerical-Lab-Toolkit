import numpy as np
from ece_numerical_lab import NumericalAnalysis


def main():
    lower_limit = 0
    upper_limit = np.pi

    result = NumericalAnalysis.integrate(
        np.sin,
        lower_limit,
        upper_limit
    )

    exact_value = 2.0
    absolute_error = abs(exact_value - result)

    print("Numerical Integration")
    print("---------------------")
    print("Function: sin(x)")
    print(f"Integration Limits: [{lower_limit}, {upper_limit:.4f}]")
    print(f"Numerical Result: {result:.10f}")
    print(f"Exact Result: {exact_value:.10f}")
    print(f"Absolute Error: {absolute_error:.2e}")


if __name__ == "__main__":
    main()
