
import numpy as np
import matplotlib.pyplot as plt

from ece_numerical_lab.visualization import EngineeringVisualization


def test_plot_continuous_signal(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)

    time = np.linspace(0, 5, 100)
    signal = 5 * np.exp(-0.5 * time)

    EngineeringVisualization.plot_continuous_signal(time, signal)

    axes = plt.gcf().axes

    assert len(axes) == 1
    assert np.allclose(axes[0].lines[0].get_ydata(), signal)

    plt.close("all")


def test_plot_discrete_signal(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)

    samples = np.arange(0, 10)
    signal = np.cos(0.2 * np.pi * samples)

    EngineeringVisualization.plot_discrete_signal(samples, signal)

    axes = plt.gcf().axes

    assert len(axes) == 1
    assert len(axes[0].containers) == 1

    plt.close("all")


def test_plot_rc_response(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)

    time = np.linspace(0, 5, 100)
    voltage = 5 * (1 - np.exp(-time))

    EngineeringVisualization.plot_rc_response(
        time,
        voltage,
        response_type="Charging"
    )

    axes = plt.gcf().axes

    assert len(axes) == 1
    assert np.allclose(axes[0].lines[0].get_ydata(), voltage)

    plt.close("all")


def test_plot_subplots(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)

    time = np.linspace(0, 5, 100)

    signal_1 = np.sin(time)
    signal_2 = np.cos(time)

    EngineeringVisualization.plot_subplots(
        time,
        [signal_1, signal_2],
        ["Sine", "Cosine"]
    )

    axes = plt.gcf().axes

    assert len(axes) == 2
    assert np.allclose(axes[0].lines[0].get_ydata(), signal_1)
    assert np.allclose(axes[1].lines[0].get_ydata(), signal_2)

    plt.close("all")


def test_plot_error_bars(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)

    x = np.array([0, 1, 2, 3])
    y = np.array([1.0, 2.0, 3.0, 4.0])
    errors = np.array([0.1, 0.2, 0.1, 0.3])

    EngineeringVisualization.plot_error_bars(x, y, errors)

    axes = plt.gcf().axes

    assert len(axes) == 1
    assert len(axes[0].containers) == 1

    plt.close("all")
