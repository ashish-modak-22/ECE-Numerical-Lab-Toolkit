import numpy as np
from ece_numerical_lab import EngineeringVisualization


def main():
    sampling_frequency = 1000
    duration = 1

    time = np.linspace(
        0,
        duration,
        sampling_frequency,
        endpoint=False
    )

    signal_1 = np.sin(2 * np.pi * 5 * time)
    signal_2 = 0.5 * np.sin(2 * np.pi * 15 * time)

    composite_signal = signal_1 + signal_2

    print("Composite Signal Analysis")
    print("-------------------------")
    print(f"Sampling Frequency: {sampling_frequency} Hz")
    print(f"Duration: {duration} seconds")
    print(f"Number of Samples: {len(time)}")
    print(f"Maximum Amplitude: {np.max(composite_signal):.2f}")
    print(f"Minimum Amplitude: {np.min(composite_signal):.2f}")

    EngineeringVisualization.plot_continuous_signal(
        time,
        composite_signal,
        title="Composite Signal (5 Hz + 15 Hz)",
        xlabel="Time (seconds)",
        ylabel="Amplitude"
    )


if __name__ == "__main__":
    main()
