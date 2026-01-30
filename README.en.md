<div align="center">

# ⌨️ Keyboard Keymap Editor and Generator

**A keyboard keymap editing and generation tool designed for Minecraft modpack authors**

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.3.5-orange.svg)](https://github.com/yourusername/keymap-generator)

</div>

---

## 📖 Table of Contents

- [✨ Features](#-features)
- [🎯 Screenshots](#-screenshots)
- [🚀 Installation](#-installation)
- [💡 Usage](#-usage)
- [📁 File Description](#-file-description)
- [👨‍💻 Author](#-author)
- [📜 License](#-license)
- [🔄 Changelog](#-changelog)

---

## ✨ Features

### 🎨 Support for Multiple Keyboard Layouts

| Layout Type | Key Count | Use Case |
|:-----------:|:---------:|:---------|
| **104-key** | 104 | Standard Full Size Keyboard |
| **96-key** | 96 | Compact Layout |
| **87-key** | 87 | TKL without Numpad |

### 🛠️ Powerful Customization Features

- ✅ **Visual Key Editing Interface** - Intuitive and easy-to-use graphical interface
- ✅ **Global Configuration Options**
  - 🔧 Key size, spacing, corner radius
  - 🎨 Key background color, border color, text color
  - 🔤 Custom fonts (system fonts supported)
- ✅ **Individual Key Customization**
  - 📝 Custom label text
  - 💡 Function description display (function displayed below key name, e.g., Q key shows "Left Peek")
  - 🎯 Custom key color
  - ✍️ Custom text color
- ✅ **Convenient Export Features**
  - 📸 One-click export keymap as PNG/JPG image
  - 💾 Configuration save and load (JSON format)

---

## 🎯 Screenshots

> *Screenshot feature coming soon, stay tuned!*

---

## 🚀 Installation

### 📋 Requirements

- **Python** 3.6 or higher
- **pip** package manager

### 📦 Installation Steps

1. **Clone or download this project to your local machine**

```bash
git clone https://gitee.com/northland_studio/keymap-generator.git
cd keymap-generator
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

---

## 💡 Usage

### 🎬 Launch the Program

```bash
python main.py
```

### 📖 User Guide

#### 1️⃣ Select Keyboard Layout

```
📍 Location: Top-left dropdown menu
📋 Options: 104-key / 96-key / 87-key
```

#### 2️⃣ Global Configuration

```
📍 Location: Right side "Global Config" tab
🔧 Adjustable Items:
   ├── Key size
   ├── Key spacing
   ├── Corner radius
   ├── Key background color
   ├── Key border color
   ├── Text color
   └── Font settings
```

#### 3️⃣ Edit Individual Keys

```
📍 Location: Click any key on keyboard → Right side "Key Edit" tab
🎨 Editable Items:
   ├── Custom label text
   ├── Function description (e.g., Left Peek, Right Peek, etc.)
   ├── Key color
   ├── Text color
   └── Reset this key
```

#### 4️⃣ Export Keymap Image

```
📍 Location: Bottom "Export Keymap" button
📋 Format: PNG / JPG
💾 Operation: Select save location → Auto generate and save
```

#### 5️⃣ Save/Load Configuration

```
📍 Location: Bottom "Save Config"/"Load Config" buttons
📋 Format: JSON
💡 Tip: Save all current settings for quick loading next time
```

---

## 📁 File Description

| Filename | Description |
|:---------|:------------|
| `main.py` | Main program file |
| `keyboard_layouts.py` | Keyboard layout data definition |
| `requirements.txt` | Python dependency list |
| `README.md` | Chinese documentation |
| `README.en.md` | English documentation |

---

## 👨‍💻 Author

<div align="center">

**🌟 Bei Yu Studio (北域工作室)**

[![Gitee](https://img.shields.io/badge/Gitee-Project-red.svg)](https://gitee.com/northland_studio)

</div>

---

## 📜 License

This project is for learning and personal use only.

---

## 🔄 Changelog

### 🎉 v1.3.5 (Latest Version)

#### Improvements
- 🔧 Precisely adjusted placeholder key widths in 104-key layout for perfect alignment
- 📐 Recalculated spacing between areas to ensure proper alignment of main keyboard, navigation keys, and numpad
- 🎯 Unified gap spacing to 0.5 standard key width for all areas, matching real keyboard layout

---

### v1.3.4

#### Fixes
- 🐛 Fixed keyboard layout switching issue: filtered out placeholder key custom data to prevent errors during switching
- 🐛 Fixed duplicate definition in 96-key layout, removed redundant numpad rows

#### Improvements
- ✨ Optimized placeholder key widths in 104-key layout for more precise layout
- 🔄 Improved data processing logic during layout switching to ensure correct data migration

---

### v1.3.3

#### Fixes
- 🐛 Fixed RuntimeError when switching keyboard layouts

#### Major Update
- 🎨 Redesigned 104-key layout: using container concept for precise alignment
- 📦 Divided keyboard into three main areas: main keyboard area, navigation keys area, numpad area
- 📝 Added detailed layout comments for easier maintenance and modification

---

### v1.3.2

#### Improvements
- 🎯 Optimized 104-key layout: adjusted placeholder key positions and sizes to better match real keyboard layout
- 📏 Fine-tuned spacing for function key groups
- 🔗 Improved alignment of navigation keys (Insert/Home/PgUp, etc.) with numpad

---

### v1.3.1

#### Fixes
- 🐛 Fixed TypeError in auto-scaling preview area feature
- 🐛 Fixed QGraphicsView and QGraphicsScene integration issues

---

### v1.3.0

#### New Features
- ✨ Optimized 104-key layout: added placeholder keys to achieve real 104-key layout effect, function keys grouped together
- 🔍 New auto-scaling preview area: keyboard automatically scales to fit window size
- 🖱️ Support drag-to-scroll in preview area
- 🎨 Improved keyboard layout display effect, closer to real keyboard

---

### v1.2.0

#### Improvements
- 🔧 Optimized 104-key layout: moved numpad to the right side to match standard keyboard layout
- 🌏 Fixed Chinese character display issues in exported images, added Chinese font support
- 📝 Fixed missing original key names issue, ensuring original key names always display on the first line
- 📏 Added auto-resizing text feature: automatically adjusts text size based on key size
- 🎨 Improved font rendering quality in exported images

---

### v1.1.0

#### New Features
- 💡 New function description feature: display function description below key name

#### Fixes
- 🐛 Fixed NameError when exporting images

---

### 🎊 v1.0.0 (Initial Release)

#### Feature Release
- ✅ Support for 104-key, 96-key, 87-key layouts
- ✅ Implement key editing and customization features
- ✅ Implement image export functionality
- ✅ Implement configuration save/load functionality

---

<div align="center">

**⭐ If this project helps you, please give it a star!**

Made with ❤️ by Bei Yu Studio

</div>