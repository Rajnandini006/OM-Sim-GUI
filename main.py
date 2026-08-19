"""
OpenModelica Simulator - Main Entry Point
A desktop application for running OpenModelica simulations.
"""

import sys
from PyQt6.QtWidgets import QApplication
from app.gui import OpenModelicaSimulatorApp


def main() -> None:
    """Main application entry point."""
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    window = OpenModelicaSimulatorApp()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()