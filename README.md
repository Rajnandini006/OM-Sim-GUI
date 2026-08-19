 OpenModelica Desktop Simulator (OM-Sim)

A professional PyQt6-based desktop application designed to execute OpenModelica simulations with a user-friendly graphical interface, dynamic input validation, and real-time result visualization.

 Overview

This project bridges the gap between OpenModelica's simulation engine and end-user accessibility. It provides a robust GUI to select compiled Modelica executables, configure simulation parameters (Start/Stop time), execute the simulation via Python subprocess, and plot the results dynamically using Matplotlib.

 Key Features

- **Intuitive GUI:** Built with PyQt6, featuring a clean and responsive user interface.
- **Dynamic Input Validation:** Enforces the strict constraint `0 <= start time < stop time < 5` using interactive `QSpinBox` widges to prevent invalid inputs.
- **Object-Oriented Design:** Strictly follows OOP principles with a clear separation of concerns (GUI logic in `gui.py`, simulation engine in `simulator.py`).
- **Real-time Visualization:** Automatically parses the simulation output (CSV) and plots the tank heights using an embedded Matplotlib canvas.
- **Robust Error Handling:** Graceful handling of missing files, simulation crashes, and invalid parameters with user-friendly pop-up messages.

 Project Structure

```text
OpenModelicaDesktop/
│
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
│
├── app/                     # Core Application Package (OOP Structure)
│   ├── __init__.py          # Package initialization
│   ├── gui.py               # PyQt6 UI components and event handling
│   └── simulator.py         # Subprocess execution and data parsing
│
├── output/                  # Compiled OpenModelica Executable & Dependencies
│   ├── TwoConnectedTanks.exe
│   ├── *.xml, *.json        # Runtime configuration files
│   └── libs/                # OS dependent libraries
│
└── models/                  # Original Modelica Source Code
    ├── package.mo
    ├── FlowConnect.mo
    ├── Tank.mo
    ├── Tank2.mo
    └── TwoConnectedTanks.mo
    ## ️ Prerequisites




Before running the application, ensure you have the following installed:
1. Python 3.6 or higher ([Download Python](https://www.python.org/downloads/))
2. OpenModelica ([Download OpenModelica](https://www.openmodelica.org/)) - Required only if you wish to recompile the model.
 
 
 
  Installation & Setup

1. Clone or Download this repositoryto your local machine.
2. Open your terminal or command prompt and navigate to the project root directory:
   bash: cd OpenModelicaDesktop
3. Install the required Python dependencies:
bash:   pip install -r requirements.txt




Methodology: Model Compilation
The TwoConnectedTanks model was compiled using the OpenModelica Connection Editor (OMEdit):
The model was structured as a proper package (NonInteractingTanks) to ensure correct scoping.
Custom connectors (FlowConnect) were used to balance flow and potential variables.
The model was simulated in OMEdit to generate the standalone executable and its dependent runtime files (.xml, .json, .dll), which are bundled in the output/ directory.


Usage Guide:
1. Launch the Application:
bash:    python main.py

2. Select Executable: Click the "Browse..." button and navigate to the output/ folder. Select TwoConnectedTanks.exe.

3. Set Parameters:
Set Start Time (e.g., 0).
Set Stop Time (e.g., 4). Note: The UI will automatically restrict values to satisfy 0 ≤ start < stop < 5.

4. Run Simulation: Click the "▶ Run Simulation" button.

5.View Results: Upon successful execution, a graph plotting the liquid heights of Tank 1 and Tank 2 over time will be displayed directly within the application window.



Name: Rajnandini Sanwariya
Email: b24bs2275@iitj.ac.in
GitHub: https://github.com/Rajnandini006
Institution: Indian Institute of Technology Jodhpur


Developed as part of the FOSSEE OpenModelica Desktop App Screening Task.

