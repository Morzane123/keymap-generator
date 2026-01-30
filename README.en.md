# Keyboard Keymap Editor and Generator

A keyboard keymap editing and generation tool designed for Minecraft modpack authors, supporting 104-key, 96-key, and 87-key keyboard layouts.

## Features

- ✅ Support for three keyboard layouts:
  - 104-key (Standard Full Size)
  - 96-key (Compact)
  - 87-key (TKL without Numpad)
- ✅ Visual key editing interface
- ✅ Highly customizable options:
  - Key size, spacing, corner radius
  - Key background color, border color, text color
  - Custom fonts (system fonts supported)
- ✅ Individual key customization:
  - Custom label text
  - Function description display (function displayed below key name, e.g., Q key shows "Left Peek")
  - Custom key color
  - Custom text color
- ✅ One-click export keymap as PNG/JPG image
- ✅ Configuration save and load (JSON format)

## Installation

### Requirements

- Python 3.6 or higher
- pip package manager

### Installation Steps

1. Clone or download this project to your local machine

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Launch the Program

```bash
python main.py
```

### User Guide

1. **Select Keyboard Layout**
   - Choose your desired keyboard layout from the dropdown menu in the top left (104-key/96-key/87-key)

2. **Global Configuration**
   - Click the "Global Config" tab on the right
   - Adjust key size, spacing, corner radius, and other parameters
   - Select key background color, border color, and text color
   - Click the "Select Font" button to set the font

3. **Edit Individual Keys**
   - Click on any key on the keyboard
   - Edit in the "Key Edit" tab on the right
   - Enter custom label text
   - Enter function description (e.g., Left Peek, Right Peek, etc.), which will be displayed below the key name
   - Select key color and text color
   - Click "Reset This Key" to restore default settings

4. **Export Keymap Image**
   - Click the "Export Keymap" button
   - Choose save location and file format (PNG/JPG)
   - The keymap image will be automatically generated and saved

5. **Save/Load Configuration**
   - Click "Save Config" to save current settings as a JSON file
   - Click "Load Config" to import a previously saved configuration

## File Description

- `main.py` - Main program file
- `keyboard_layouts.py` - Keyboard layout data definition
- `requirements.txt` - Python dependency list

## Author

Bei Yu Studio (北域工作室)

## License

This project is for learning and personal use only.

## Changelog

### v1.3.5
- Precisely adjusted placeholder key widths in 104-key layout for perfect alignment
- Recalculated spacing between areas to ensure proper alignment of main keyboard, navigation keys, and numpad
- Unified gap spacing to 0.5 standard key width for all areas, matching real keyboard layout

### v1.3.4
- Fixed keyboard layout switching issue: filtered out placeholder key custom data to prevent errors during switching
- Fixed duplicate definition in 96-key layout, removed redundant numpad rows
- Optimized placeholder key widths in 104-key layout for more precise layout
- Improved data processing logic during layout switching to ensure correct data migration

### v1.3.3
- Fixed RuntimeError when switching keyboard layouts
- Redesigned 104-key layout: using container concept for precise alignment
- Divided keyboard into three main areas: main keyboard area, navigation keys area, numpad area
- Added detailed layout comments for easier maintenance and modification

### v1.3.2
- Optimized 104-key layout: adjusted placeholder key positions and sizes to better match real keyboard layout
- Fine-tuned spacing for function key groups
- Improved alignment of navigation keys (Insert/Home/PgUp, etc.) with numpad

### v1.3.1
- Fixed TypeError in auto-scaling preview area feature
- Fixed QGraphicsView and QGraphicsScene integration issues

### v1.3.0
- Optimized 104-key layout: added placeholder keys to achieve real 104-key layout effect, function keys grouped together
- New auto-scaling preview area: keyboard automatically scales to fit window size
- Support drag-to-scroll in preview area
- Improved keyboard layout display effect, closer to real keyboard

### v1.2.0
- Optimized 104-key layout: moved numpad to the right side to match standard keyboard layout
- Fixed Chinese character display issues in exported images, added Chinese font support
- Fixed missing original key names issue, ensuring original key names always display on the first line
- Added auto-resizing text feature: automatically adjusts text size based on key size
- Improved font rendering quality in exported images

### v1.1.0
- New function description feature: display function description below key name
- Fixed NameError when exporting images

### v1.0.0
- Initial release
- Support for 104-key, 96-key, 87-key layouts
- Implement key editing and customization features
- Implement image export functionality
- Implement configuration save/load functionality