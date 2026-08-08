# Root Finding Calculator App

## Description
This project is a GUI-based application that finds the roots of nonlinear equations using numerical methods.  
It allows users to input mathematical functions and compute their roots efficiently.


## Objective
- To implement numerical methods for solving equations of the form f(x) = 0
- To provide an interactive graphical interface for users
- To understand convergence of root-finding algorithms


## Features
- User-friendly GUI
- Supports custom mathematical functions
- Implements:
  - Bisection Method
  - Newton-Raphson Method
- Displays:
  - Root value
  - Number of iterations
  - Error handling for invalid inputs


## Methods Used

### 1. Bisection Method
- Works on interval [a, b]
- Requires sign change (f(a) * f(b) < 0)
- Guaranteed convergence

### 2. Regula Falsi Method (False Position)
- Similar to Bisection Method
- Uses a weighted formula instead of midpoint
- Faster convergence than Bisection in many cases

### 3. Newton-Raphson Method
- Uses initial guess
- Faster convergence
- Uses derivative (numerical approximation)


## 🛠️ Technologies Used
- Python
- Tkinter (for GUI)


## Requirements
- Python 3.x
- Any Python IDE (VS Code recommended)


## How to Run
1. Download or clone the project
2. Open folder in VS Code
3. Run the following command:

