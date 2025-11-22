#!/usr/bin/env python3
# GhostTrack GUI Launcher

import sys
import os
from pathlib import Path

def main():
    """Launch the GhostTrack GUI application."""
    print("Starting GhostTrack GUI Interface...")
    
    # Get the directory where this script is located
    script_dir = Path(__file__).parent.absolute()
    gui_file = script_dir / "ghosttrack_gui.py"
    
    if not gui_file.exists():
        print(f"Error: ghosttrack_gui.py not found at {gui_file}")
        return 1
    
    # Import and run the GUI application
    try:
        import ghosttrack_gui
        ghosttrack_gui.main()
    except ImportError as e:
        print(f"Error importing ghosttrack_gui: {e}")
        print("Make sure all dependencies are installed with: pip install -r requirements.txt")
        return 1
    except Exception as e:
        print(f"Error running GhostTrack GUI: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())