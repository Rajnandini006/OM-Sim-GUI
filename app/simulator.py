"""
Simulator Module
Handles OpenModelica simulation execution and result processing.
"""

import os
import subprocess
from typing import Optional, Tuple
import pandas as pd


class OpenModelicaSimulator:
    """Class to handle OpenModelica simulation execution."""
    
    def __init__(self, executable_path: str) -> None:
        """
        Initialize the simulator.
        
        Args:
            executable_path: Path to the compiled OpenModelica executable
        """
        self.executable_path = executable_path
        self.executable_dir = os.path.dirname(executable_path)
    
    def run_simulation(
        self, 
        start_time: int, 
        stop_time: int
    ) -> Tuple[bool, str, Optional[pd.DataFrame]]:
        """
        Run the OpenModelica simulation.
        
        Args:
            start_time: Simulation start time
            stop_time: Simulation stop time
            
        Returns:
            Tuple of (success: bool, message: str, results: DataFrame or None)
        """
        if not os.path.isfile(self.executable_path):
            return False, "Executable file not found", None
        
        csv_output = os.path.join(self.executable_dir, "simulation_result.csv")
        
        command = [
            self.executable_path,
            "-override", f"startTime={start_time},stopTime={stop_time}",
            "-r", csv_output,
            "-outputFormat", "csv"
        ]
        
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True,
                cwd=self.executable_dir
            )
            
            # Read results
            if os.path.exists(csv_output):
                df = pd.read_csv(csv_output)
                return True, "Simulation completed successfully", df
            else:
                return True, "Simulation completed but no results found", None
                
        except subprocess.CalledProcessError as e:
            return False, f"Simulation failed: {e.stderr}", None
        except Exception as e:
            return False, f"Error: {str(e)}", None