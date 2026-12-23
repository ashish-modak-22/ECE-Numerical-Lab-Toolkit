# ⚡ ECE Numerical Lab
 
**A scientific numerical computing toolkit for Electronics, Communication and Electrical Engineering.**
 
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Version](https://img.shields.io/badge/version-0.1.0-blue)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-1.15%2B-8CAAE6?logo=scipy&logoColor=white)
![SymPy](https://img.shields.io/badge/SymPy-3B5526?logo=sympy&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)
 
`electronics` `electrical` `numerical-methods` `circuit-analysis` `signals` `linear-algebra` `symbolic-math` `data-analysis`
 
---
 
## 📑 Table of Contents
 
1. [About the Project](#-about-the-project)
2. [Features](#-features)
3. [Tech Stack](#-tech-stack)
4. [Architecture](#-architecture)
5. [Project Structure](#-project-structure)
6. [Installation](#-installation)
7. [Quick Start](#-quick-start)
8. [Module Guide and API Reference](#-module-guide-and-api-reference)
9. [Real-World Engineering Problems](#-real-world-engineering-problems)
10. [Example Scripts](#-example-scripts)
11. [Testing](#-testing)
12. [Troubleshooting](#-troubleshooting)
13. [Limitations](#-limitations)
14. [Roadmap](#-roadmap)
15. [Contributing](#-contributing)
16. [License and Author](#-license-and-author)
 
---
 
## 📖 About the Project
 
Engineering students and practitioners repeatedly solve the same kinds of mathematics: simultaneous circuit equations, differential equations for transients, integrals for energy, and statistics on lab readings.
 
**ECE Numerical Lab** wraps NumPy, SciPy, SymPy, pandas and Matplotlib behind five small, readable classes, so that you can focus on the engineering problem instead of remembering five different library interfaces.
 
**Who it is for:** ECE and EEE students, lab instructors, hobbyists and engineers who need quick calculations and plots.
 
```mermaid
flowchart LR
    P["🔌 Engineering problem"] --> M["📐 Mathematical model"]
    M --> T["⚡ ECE Numerical Lab"]
    T --> N["Numbers"]
    T --> S["Formulas"]
    T --> G["Graphs"]
    N --> D["✅ Design decision"]
    S --> D
    G --> D
```
 
---

## ✨ Features
 
| Module | Class | What it does |
|---|---|---|
| Linear algebra | `LinearAlgebra` | Linear systems, determinant, inverse, eigenvalues and eigenvectors, least squares |
| Numerical analysis | `NumericalAnalysis` | Differentiation, integration, interpolation, ODE solving |
| Symbolic mathematics | `SymbolicMath` | Differentiate, integrate, simplify, expand, factor, solve equations and ODEs |
| Visualization | `EngineeringVisualization` | Continuous and discrete signals, RC response, subplots, error bars |
| Experimental data | `ExperimentalDataAnalysis` | CSV import and export, missing-value handling, statistics |
 
---
 
## 🧰 Tech Stack
 
| Tool | Role in this project |
|---|---|
| **Python 3.10+** | Programming language |
| **NumPy** | Arrays, matrices and linear algebra |
| **SciPy 1.15+** | `derivative`, `quad`, `solve_ivp`, `interp1d` |
| **SymPy** | Exact symbolic mathematics |
| **pandas** | Tables and CSV files |
| **Matplotlib** | Plots |
| **pytest** | Automated tests (development only) |
| **setuptools** | Packaging, configured in `pyproject.toml` |
 
---
 
## 🏗 Architecture
 
### Package and dependencies
 
```mermaid
flowchart TD
    U["Your script / notebook"] --> I["ece_numerical_lab<br/>__init__.py"]
    I --> LA["linear_algebra.py"]
    I --> NA["numerical_analysis.py"]
    I --> SM["symbolic_math.py"]
    I --> VI["visualization.py"]
    I --> DA["data_analysis.py"]
    LA --> NP["NumPy"]
    NA --> NP
    NA --> SC["SciPy"]
    SM --> SY["SymPy"]
    VI --> NP
    VI --> MP["Matplotlib"]
    DA --> PD["pandas"]
```
 
### Classes and methods
 
All methods are static, so you call them directly on the class without creating an object.
 
```mermaid
classDiagram
    class LinearAlgebra {
        +solve_linear_system(A, b)
        +calculate_determinant(A)
        +calculate_eigenvalues(A)
        +calculate_eigenvectors(A)
        +calculate_inverse(A)
        +solve_least_squares(A, b)
    }
    class NumericalAnalysis {
        +differentiate(function, x, tolerance)
        +integrate(function, a, b)
        +interpolate(x, y, x_new, method)
        +solve_ode(function, t_span, y0, t_eval, method)
    }
    class SymbolicMath {
        +differentiate(expression, varibale)
        +integrate(expression, variable)
        +simplify(expression)
        +expand(expression)
        +factor(expression)
        +solve_equation(expression, variable)
        +solve_ode(equation, function)
    }
    class EngineeringVisualization {
        +plot_continuous_signal(time, signal)
        +plot_discrete_signal(samples, signal)
        +plot_rc_response(time, voltage, response_type)
        +plot_subplots(time, signals, labels)
        +plot_error_bars(x, y, errors)
    }
    class ExperimentalDataAnalysis {
        +import_csv(file_path)
        +export_csv(data, file_path)
        +handle_missing_values(data)
        +calculate_statistics(data)
    }
```
 
---
## 📂 Project Structure
 
```text
.
├── ece_numerical_lab/          # The package
│   ├── __init__.py             # Exposes the five classes
│   ├── linear_algebra.py
│   ├── numerical_analysis.py
│   ├── symbolic_math.py
│   ├── visualization.py
│   └── data_analysis.py
├── examples/                   # Runnable demonstrations
│   ├── matrix_solver.py
│   ├── numerical_integration.py
│   ├── rc_circuit.py
│   ├── signal_analysis.py
│   ├── experimental_data.py
│   ├── sample_measurements.csv     # Input data
│   └── exported_measurements.csv   # Generated output
├── tests/                      # One test file per module
├── pyproject.toml              # Package metadata and build settings
├── requirements.txt            # Runtime dependencies
├── LICENSE
└── README.md
```
 
---
 
## 🚀 Installation
 
This package is **not published on PyPI**, so `pip install ece-numerical-lab` will not install this project. Use one of the methods below.
 
```mermaid
flowchart TD
    Q{"What do you want to do?"}
    Q -->|"Try or develop it"| A["Clone, then pip install -e ."]
    Q -->|"Just use it"| B["pip install from GitHub URL"]
    Q -->|"Share it offline"| C["Build a .whl file and send it"]
    A --> R["import ece_numerical_lab"]
    B --> R
    C --> R
```
 
**Prerequisites:** Python 3.10 or newer and pip. Git is needed for Methods 1 and 2.
 
> Replace `<your-username>/<repo-name>` with the real GitHub path.
 
### Step 0: Create a virtual environment (recommended)
 
```bash
python -m venv .venv
 
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
 
# Linux / macOS
source .venv/bin/activate
```
 
### Method 1: Clone and install (for development)
 
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
pip install -e .
```
 
The `-e` (editable) option means your code changes take effect without reinstalling. If you downloaded a ZIP instead, extract it, open a terminal in the folder containing `pyproject.toml`, and run `pip install .`
 
### Method 2: Install directly from GitHub
 
```bash
pip install git+https://github.com/<your-username>/<repo-name>.git
```
 
### Method 3: Build a wheel and share it
 
```bash
pip install build
python -m build
```
 
This creates `dist/ece_numerical_lab-0.1.0-py3-none-any.whl`. Send that file to anyone, who can then run:
 
```bash
pip install ece_numerical_lab-0.1.0-py3-none-any.whl
```
 
The computer still needs internet access (or a local package cache) to fetch the dependencies.
 
### Verify the installation
 
```bash
python -c "import ece_numerical_lab; print('Installed successfully')"
```
 
---
## ⚡ Quick Start
 
Create a file `demo.py` anywhere:
 
```python
from ece_numerical_lab import LinearAlgebra
 
solution = LinearAlgebra.solve_linear_system([[2, 1], [1, 3]], [5, 6])
print(solution)  # [1.8 1.4]
```
 
```bash
python demo.py
```
 
```mermaid
sequenceDiagram
    actor User
    participant Script as demo.py
    participant Lab as LinearAlgebra
    participant NumPy
    User->>Script: python demo.py
    Script->>Lab: solve_linear_system(A, b)
    Lab->>Lab: Validate types and shapes
    alt Input is invalid
        Lab-->>Script: raise ValueError
    else Input is valid
        Lab->>NumPy: np.linalg.solve(A, b)
        NumPy-->>Lab: solution
        Lab-->>Script: solution
    end
    Script-->>User: Printed result
```
 
---
 
## 📚 Module Guide and API Reference
 
### 1. `LinearAlgebra`
 
| Method | Returns | Typical engineering use |
|---|---|---|
| `solve_linear_system(A, b)` | Solution of Ax = b | Mesh and nodal analysis |
| `calculate_determinant(A)` | Determinant | Checking whether a system has a unique solution |
| `calculate_inverse(A)` | Inverse matrix | Converting Z-parameters to Y-parameters |
| `calculate_eigenvalues(A)` | Eigenvalues | Stability of state-space systems |
| `calculate_eigenvectors(A)` | `(eigenvalues, eigenvectors)` | Modal analysis |
| `solve_least_squares(A, b)` | Best-fit solution | Sensor calibration and curve fitting |
 
Invalid input, such as a non-square matrix or mismatched sizes, raises `ValueError`. `solve_least_squares` accepts non-square matrices.
 
### 2. `NumericalAnalysis`
 
| Method | Returns | Typical engineering use |
|---|---|---|
| `differentiate(function, x, tolerance=1e-10)` | `float` | Inductor voltage from current, rate of change |
| `integrate(function, a, b)` | `float` | Energy, charge, average and RMS values |
| `interpolate(x, y, x_new, method="linear")` | Array | Reading between datasheet points |
| `solve_ode(function, t_span, y0, t_eval=None, method="RK45")` | SciPy result (`.t`, `.y`) | RC, RL and RLC transients |
 
Interpolation methods are `linear`, `nearest`, `quadratic` and `cubic`. The known `x` values must be strictly increasing, and values outside their range are rejected. `quadratic` needs at least 3 points and `cubic` at least 4.
 
### 3. `SymbolicMath`
 
Works with SymPy expressions and gives exact formulas.
 
| Method | Purpose |
|---|---|
| `differentiate(expression, varibale)` | Derivative |
| `integrate(expression, variable)` | Indefinite integral (without the constant) |
| `simplify(expression)` | Simplify |
| `expand(expression)` | Expand brackets |
| `factor(expression)` | Factorise, for example to find poles and zeros |
| `solve_equation(expression, variable)` | Solve `expression = 0` |
| `solve_ode(equation, function)` | Exact ODE solution |
 
> Note: the parameter of `differentiate` is currently spelled `varibale`. Pass it positionally.
 
### 4. `EngineeringVisualization`
 
| Method | Draws |
|---|---|
| `plot_continuous_signal(time, signal, title, xlabel, ylabel)` | Analog waveform |
| `plot_discrete_signal(samples, signal, title, xlabel, ylabel)` | Stem plot of a sampled signal |
| `plot_rc_response(time, voltage, response_type="Charging")` | Capacitor charging or discharging curve |
| `plot_subplots(time, signals, labels, title)` | Several signals stacked vertically |
| `plot_error_bars(x, y, errors, title, xlabel, ylabel)` | Measurements with uncertainty |
 
The `title`, `xlabel` and `ylabel` arguments are optional. Each method opens a plot window.

---
 
### 5. `ExperimentalDataAnalysis`
 
| Method | Purpose |
|---|---|
| `import_csv(file_path)` | Load a CSV file into a DataFrame |
| `export_csv(data, file_path)` | Save a DataFrame without the index column |
| `handle_missing_values(data)` | Fill missing numeric values with the column mean (returns a copy) |
| `calculate_statistics(data)` | Mean, median (`50%`), standard deviation and variance |
 
```mermaid
flowchart LR
    A[("Lab CSV")] --> B["import_csv"]
    B --> C["handle_missing_values"]
    C --> D["calculate_statistics"]
    C --> E["export_csv"]
    E --> F[("Cleaned CSV")]
    D --> G["Lab report"]
```
 
---
 
## 🔧 Real-World Engineering Problems
 
```mermaid
mindmap
  root((ECE Numerical Lab))
    Circuits
      Mesh analysis
      AC phasors
      RC and RLC transients
    Power and energy
      Resistor energy
      Maximum power transfer
    Instrumentation
      Sensor calibration
      Datasheet lookup
      Lab statistics
    Signals and control
      Waveform plots
      Sampling
      Stability
```
 
Each snippet below runs on its own after installation.
 
### Problem 1: Mesh currents in a DC circuit
 
Two loops satisfy `10·I1 − 4·I2 = 12` and `−4·I1 + 9·I2 = 0`.
 
```python
from ece_numerical_lab import LinearAlgebra
 
I = LinearAlgebra.solve_linear_system([[10, -4], [-4, 9]], [12, 0])
print(I.round(4))   # [1.4595 0.6486]  (amperes)
```
 
### Problem 2: AC circuit with phasors
 
Complex numbers work too, so reactances can be written with `j`.
 
```python
from ece_numerical_lab import LinearAlgebra
 
Z = [[10 + 5j, -5j], [-5j, 8 - 2j]]
V = [10, 0]
I = LinearAlgebra.solve_linear_system(Z, V)
print(abs(I).round(4))   # current magnitudes in amperes
```
 
### Problem 3: Series RLC transient
 
For a 5 V step with R = 10 Ω, L = 0.1 H and C = 1000 µF:
 
```python
import numpy as np
from ece_numerical_lab import NumericalAnalysis, EngineeringVisualization
 
R, L, C, Vs = 10, 0.1, 1000e-6, 5
 
def rlc(t, state):
    vc, i = state
    return [i / C, (Vs - R * i - vc) / L]
 
t = np.linspace(0, 0.2, 500)
result = NumericalAnalysis.solve_ode(rlc, (0, 0.2), [0, 0], t_eval=t)
 
EngineeringVisualization.plot_continuous_signal(
    result.t, result.y[0], title="Capacitor voltage", ylabel="Voltage (V)"
)
```
---
### Problem 4: Energy dissipated in a resistor
 
A voltage `10·e^(−t)` V is applied across 100 Ω for 5 seconds.
 
```python
import numpy as np
from ece_numerical_lab import NumericalAnalysis
 
energy = NumericalAnalysis.integrate(lambda t: (10 * np.exp(-t))**2 / 100, 0, 5)
print(f"{energy:.4f} J")   # 0.5000 J
```
 
### Problem 5: Maximum power transfer
 
Find the load resistance that receives the most power from a source.
 
```python
import sympy as sp
from ece_numerical_lab import SymbolicMath
 
V, Rs, RL = sp.symbols("V Rs RL", positive=True)
power = V**2 * RL / (Rs + RL)**2
 
slope = SymbolicMath.differentiate(power, RL)
print(SymbolicMath.solve_equation(SymbolicMath.simplify(slope), RL))   # [Rs]
```
 
### Problem 6: Sensor calibration
 
Fit `voltage = gain × temperature + offset` to measured readings.
 
```python
from ece_numerical_lab import LinearAlgebra
 
temperature = [0, 25, 50, 75, 100]
voltage = [0.02, 0.27, 0.51, 0.77, 1.01]
 
A = [[t, 1] for t in temperature]
gain, offset = LinearAlgebra.solve_least_squares(A, voltage)
print(f"gain = {gain:.5f} V/°C, offset = {offset:.4f} V")
# gain = 0.00992 V/°C, offset = 0.0200 V
```
 
### Problem 7: Stability of a system
 
A continuous-time linear system is asymptotically stable when every eigenvalue has a negative real part.
 
```python
from ece_numerical_lab import LinearAlgebra
 
eigenvalues = LinearAlgebra.calculate_eigenvalues([[0, 1], [-10, -100]])
print("Stable" if all(eigenvalues.real < 0) else "Not stable")   # Stable
```
 
### Problem 8: Reading between datasheet points
 
The values here are illustrative, not from a particular datasheet.
 
```python
from ece_numerical_lab import NumericalAnalysis
 
temperature = [0, 25, 50, 75]
resistance = [32.6, 10.0, 3.6, 1.5]   # kilo-ohms
 
print(NumericalAnalysis.interpolate(temperature, resistance, 37.5))   # 6.8
```
 
---
 
## 🧪 Example Scripts
 
Install the package first, then run these from the project folder.
 
| Command | Demonstrates |
|---|---|
| `python examples/matrix_solver.py` | Solving two simultaneous equations (x = 1.80, y = 1.40) |
| `python examples/numerical_integration.py` | Integral of sin(x) from 0 to π, compared with the exact value 2 |
| `python examples/rc_circuit.py` | RC charging curve: 5 V, 1 kΩ, 1000 µF, time constant 1 s |
| `python examples/signal_analysis.py` | A composite 5 Hz + 15 Hz signal sampled at 1000 Hz |
| `python examples/experimental_data.py` | CSV import, cleaning, statistics and export |
 
`experimental_data.py` overwrites `examples/exported_measurements.csv` each time it runs.
 
---
 
## ✅ Testing
 
The project has **31 tests** covering all five modules.
 
```bash
pip install pytest
python -m pytest
```
 
---
 
## 🛠 Troubleshooting
 
| Problem | Solution |
|---|---|
| `ModuleNotFoundError: ece_numerical_lab` | Activate the right environment and run `pip install .` |
| `ModuleNotFoundError: scipy.differentiate` | Upgrade SciPy: `pip install -U "scipy>=1.15"` |
| No plot window appears | Use a desktop session or a Jupyter notebook with a graphical Matplotlib backend |
| PowerShell blocks activation | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then activate again |
 
---
 
## ⚠ Limitations
 
- This is an early version (0.1.0) intended for learning and quick analysis. Verify results independently before using them in safety-critical design.
- `NumericalAnalysis.differentiate` and `integrate` return only the estimate, without reporting the error or convergence status.
- Plot methods display figures but do not return or save them.
- `handle_missing_values` does not fill non-numeric columns.
 
---
 
## 🗺 Roadmap
 
Ideas for future versions (not yet implemented):
 
- [ ] FFT and frequency-spectrum analysis
- [ ] Digital filter design
- [ ] Bode and pole-zero plots
- [ ] Option to save plots to files
- [ ] Publish on PyPI
 
---
 
## 🤝 Contributing
 
1. Fork the repository.
2. Create a branch: `git checkout -b feature/my-feature`
3. Make your changes and add tests.
4. Run `python -m pytest`.
5. Commit, push and open a pull request.
 
---
 
## 📄 License and Author
 
**License:** not yet specified.
 
**Author:** *Ashish Modak*, [GitHub profile](https://github.com/ashish-modak-22)
 
