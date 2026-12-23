import numpy as np
import matplotlib.pyplot as plt



class EngineeringVisualization:
    """
      This provides visualization tools for engineering applications
    """

    @staticmethod
    def plot_continuous_signal(time, signal, title="Continuous-Time Signal", xlabel="Time(S)", ylabel="Amplitude"):

        plt.figure(figsize=(8,5))
        plt.plot(time, signal, label="Signal")
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(True)
        plt.legend()
        plt.show()

    @staticmethod
    def plot_discrete_signal(samples, signal, title="Discrete-Time Signal", xlabel="Sample Index(n)", ylabel="Amplitude"):

        plt.figure(figsize=(8,5))
        plt.stem(samples, signal)
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(True)
        plt.show()

    @staticmethod
    def plot_rc_response(time, voltage, response_type="Charging"):

        plt.figure(figsize=(8,5))
        plt.plot(time, voltage, label=f"RC {response_type} Response")
        plt.title(f"RC Circuit {response_type} Response")
        plt.xlabel("Time (seconds)")
        plt.ylabel("Capacitor Voltage (V)")
        plt.grid(True)
        plt.legend()
        plt.show()

    @staticmethod
    def plot_subplots(time, signals, labels, title="Engineering Signals"):

        figure, axes = plt.subplots(len(signals), 1, figsize=(8, 5*len(signals)))

        if len(signals) == 1:
            axes = [axes]

        for axis, signal, label in zip(axes, signals, labels):
            axis.plot(time, signal, label=label)
            axis.set_xlabel("Time(Seconds)")
            axis.set_ylabel("Amplitude")
            axis.set_title(label)
            axis.grid(True)
            axis.legend()

        figure.suptitle(title)
        figure.tight_layout()
        plt.show()

    @staticmethod
    def plot_error_bars(x,y,errors, title="Experimental data with errors", xlabel="Time(S)", ylabel="Measured Quantity"):

        plt.figure(figsize=(8,5))
        plt.errorbar(x, y, yerr=errors, fmt='o', capsize=5, label="Experimental Measurements")
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(True)
        plt.legend()
        plt.show()