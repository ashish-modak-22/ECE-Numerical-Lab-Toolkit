import numpy as np
from ece_numerical_lab import EngineeringVisualization


def main():
    supply_voltage = 5
    resistance = 1000
    capacitance = 1000e-6

    time_constant = resistance * capacitance

    time = np.linspace(0, 5, 500)

    voltage = supply_voltage * (
        1 - np.exp(-time / time_constant)
    )

    print("RC Circuit Charging Response")
    print("----------------------------")
    print(f"Supply Voltage: {supply_voltage} V")
    print(f"Resistance: {resistance} Ohms")
    print(f"Capacitance: {capacitance} F")
    print(f"Time Constant: {time_constant} seconds")
    print(f"Final Voltage: {voltage[-1]:.2f} V")

    EngineeringVisualization.plot_rc_response(
        time,
        voltage,
        response_type="Charging"
    )


if __name__ == "__main__":
    main()
