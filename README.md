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
