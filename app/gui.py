"""
GUI Module
PyQt6-based graphical user interface for OpenModelica Simulator.
"""

import os
from typing import Optional

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from PyQt6.QtWidgets import (
    QApplication, QFileDialog, QHBoxLayout, QLabel, QLineEdit, 
    QMainWindow, QMessageBox, QPushButton, 
    QSpinBox, QVBoxLayout, QWidget, QGroupBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from app.simulator import OpenModelicaSimulator


class OpenModelicaSimulatorApp(QMainWindow):
    """Main application window for OpenModelica Simulator."""
    
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("OpenModelica Simulator GUI")
        self.setMinimumSize(700, 500)
        self.simulator: Optional[OpenModelicaSimulator] = None
        self._init_ui()
    
    def _init_ui(self) -> None:
        """Initialize the user interface."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        
        # Title
        title = QLabel(" OpenModelica Desktop Simulator")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title)
        
        # Configuration Group
        config_group = QGroupBox("Simulation Configuration")
        config_layout = QVBoxLayout(config_group)
        
        # Executable Selection
        exe_layout = QHBoxLayout()
        exe_label = QLabel("Model Executable:")
        exe_label.setMinimumWidth(120)
        self.exe_input = QLineEdit()
        self.exe_input.setPlaceholderText("Select TwoConnectedTanks.exe...")
        self.exe_input.setReadOnly(True)
        self.browse_btn = QPushButton("Browse...")
        self.browse_btn.clicked.connect(self._browse_executable)
        
        exe_layout.addWidget(exe_label)
        exe_layout.addWidget(self.exe_input)
        exe_layout.addWidget(self.browse_btn)
        config_layout.addLayout(exe_layout)
        
        # Time Parameters
        time_layout = QHBoxLayout()
        
        # Start Time
        start_layout = QVBoxLayout()
        start_label = QLabel("Start Time (s):")
        self.start_input = QSpinBox()
        self.start_input.setRange(0, 3)
        self.start_input.setValue(0)
        self.start_input.valueChanged.connect(self._update_stop_range)
        start_layout.addWidget(start_label)
        start_layout.addWidget(self.start_input)
        
        # Stop Time
        stop_layout = QVBoxLayout()
        stop_label = QLabel("Stop Time (s):")
        self.stop_input = QSpinBox()
        self.stop_input.setRange(1, 4)
        self.stop_input.setValue(4)
        stop_layout.addWidget(stop_label)
        stop_layout.addWidget(self.stop_input)
        
        time_layout.addLayout(start_layout)
        time_layout.addLayout(stop_layout)
        config_layout.addLayout(time_layout)
        
        main_layout.addWidget(config_group)
        
        # Run Button
        self.run_btn = QPushButton("▶ Run Simulation")
        self.run_btn.setStyleSheet(
            "QPushButton { background-color: #4CAF50; color: white; "
            "padding: 12px; font-size: 14px; font-weight: bold; border-radius: 5px; }"
            "QPushButton:hover { background-color: #45a049; }"
        )
        self.run_btn.clicked.connect(self._run_simulation)
        main_layout.addWidget(self.run_btn)
        
        # Results Group
        self.results_group = QGroupBox("Simulation Results")
        self.results_group.setEnabled(False)
        results_layout = QVBoxLayout(self.results_group)
        
        self.status_label = QLabel("Status: Ready")
        results_layout.addWidget(self.status_label)
        
        # Matplotlib Canvas
        self.figure, self.axes = plt.subplots(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        results_layout.addWidget(self.canvas)
        
        main_layout.addWidget(self.results_group)
        
        main_layout.addStretch()
    
    def _browse_executable(self) -> None:
        """Open file dialog to select executable."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select OpenModelica Executable",
            "",
            "Executable Files (*.exe);;All Files (*)"
        )
        if file_path:
            self.exe_input.setText(file_path)
            self.simulator = OpenModelicaSimulator(file_path)
    
    def _update_stop_range(self) -> None:
        """Update stop time minimum based on start time."""
        start = self.start_input.value()
        self.stop_input.setMinimum(start + 1)
        if self.stop_input.value() <= start:
            self.stop_input.setValue(start + 1)
    
    def _run_simulation(self) -> None:
        """Execute simulation and display results."""
        if not self.simulator:
            QMessageBox.warning(
                self,
                "No Executable",
                "Please select an executable file first."
            )
            return
        
        start_time = self.start_input.value()
        stop_time = self.stop_input.value()
        
        # Validation
        if not (0 <= start_time < stop_time < 5):
            QMessageBox.critical(
                self,
                "Validation Error",
                "Condition must be: 0 <= start time < stop time < 5"
            )
            return
        
        # Update UI
        self.run_btn.setEnabled(False)
        self.status_label.setText("Status: Running simulation...")
        QApplication.processEvents()
        
        # Run simulation
        success, message, results = self.simulator.run_simulation(
            start_time, stop_time
        )
        
        if success:
            self.status_label.setText(f"Status: {message}")
            self.results_group.setEnabled(True)
            
            if results is not None:
                self._plot_results(results)
            
            QMessageBox.information(
                self,
                "Success",
                "Simulation completed successfully!"
            )
        else:
            self.status_label.setText("Status: Failed")
            QMessageBox.critical(self, "Simulation Error", message)
        
        self.run_btn.setEnabled(True)
    
    def _plot_results(self, df: pd.DataFrame) -> None:
        """Plot simulation results."""
        self.axes.clear()
        
        if 'time' in df.columns:
            # Try to find tank height variables
            tank1_col = next((c for c in df.columns if 'tank1' in c.lower() and 'h' in c.lower()), None)
            tank2_col = next((c for c in df.columns if 'tank2' in c.lower() and 'h' in c.lower()), None)
            
            if tank1_col:
                self.axes.plot(df['time'], df[tank1_col], label='Tank 1 Height', linewidth=2)
            if tank2_col:
                self.axes.plot(df['time'], df[tank2_col], label='Tank 2 Height', linewidth=2)
            
            self.axes.set_xlabel('Time (s)', fontsize=11)
            self.axes.set_ylabel('Height (m)', fontsize=11)
            self.axes.set_title('Two Connected Tanks Simulation', fontsize=13, fontweight='bold')
            self.axes.legend()
            self.axes.grid(True, alpha=0.3)
            self.canvas.draw()
        else:
            self.axes.text(0.5, 0.5, 'No time data available', 
                          ha='center', va='center', transform=self.axes.transAxes)
            self.canvas.draw()