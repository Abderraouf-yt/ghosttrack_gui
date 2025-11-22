# GhostTrack - Complete Project Documentation

## Attribution and License

**IMPORTANT: This is a fork of the original GhostTrack project by HunxByts with GUI enhancements. All original credit goes to the original author.**

- Original Repository: https://github.com/HunxByts/GhostTrack
- Original Author: HunxByts
- This project maintains the same license as the original project

## Table of Contents
1. [Original CLI Tool](#original-cli-tool)
2. [New GUI Interface](#new-gui-interface)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Features Comparison](#features-comparison)
6. [Legal Disclaimer](#legal-disclaimer)

## Original CLI Tool
The original GhostTrack tool is a command-line interface (CLI) application that provides OSINT (Open Source Intelligence) capabilities. It allows users to track:

- IP addresses (location, ISP, timezone, etc.)
- Phone numbers (carrier, location, timezone, etc.)
- Usernames (across multiple social platforms)

This functionality was created by HunxByts and is attributed to the original author.

## New GUI Interface
A modern, user-friendly GUI interface has been added to provide a more accessible experience for users who prefer graphical applications over command-line tools. The GUI maintains all the functionality of the original tool with enhanced usability.

### Features of the GUI:
- **Tabbed Interface**: Separate tabs for each tracking function
- **Real-time Status Updates**: Shows progress while tracking
- **Threaded Operations**: UI doesn't freeze during operations
- **Improved Output Display**: Clean, formatted results
- **Better Error Handling**: Clear error messages
- **Cross-platform Compatibility**: Works on Windows, macOS, and Linux

GUI Enhancement by Qwen, built on the original functionality by HunxByts.

## Installation

### For Original CLI Tool:
```bash
git clone https://github.com/HunxByts/GhostTrack.git
cd GhostTrack
pip3 install -r requirements.txt
```

### For GUI Interface:
The GUI is located in the `GUI_Interface` subdirectory. Install the same dependencies:
```bash
cd GUI_Interface
pip install -r requirements.txt
```

## Usage

### Using the Original CLI Tool:
Run the original command-line tool:
```bash
python3 GhostTR.py
```

### Using the New GUI Interface:
Run the GUI application:
```bash
# Direct execution
python ghosttrack_gui.py

# Or use the launcher script
python launch_gui.py

# On Windows, you can also use the batch file
start_gui.bat
```

## Features Comparison

| Feature | Original CLI | New GUI |
|--------|-------------|---------|
| Interface | Text-based | Graphical with tabs |
| Usability | Requires command-line knowledge | Intuitive point-and-click |
| Output Display | Terminal output | Formatted text boxes |
| Threading | Sequential operations | Threaded operations |
| Learning Curve | Moderate | Low |
| User Experience | Basic | Enhanced |
| Platform Compatibility | All platforms | All platforms |
| Functionality | All features available | All features available |

## Legal Disclaimer
This tool is for educational purposes only. Use responsibly and in accordance with local laws and regulations. The original authors are not responsible for any misuse of this tool. Always obtain proper authorization before conducting any information gathering activities.

## About
- **Original Author**: HunxByts
- **GUI Enhancement**: Qwen
- **Version**: 2.2 (with GUI Enhancement)
- **License**: Same as original project - attributed to HunxByts