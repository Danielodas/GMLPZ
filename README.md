# GMLPZ – Windows Version

A simple Python script to display the mod list of a selected **Project Zomboid** save.

## Features

- Automatically detects the current Windows user.
- Supports game modes from Project Zomboid Build 41 and Build 42.
- Lists available game saves for the selected game mode.
- Allows you to select a save from the available list.
- Reads the selected save's `mods.txt` file.
- Displays all installed mods in an ordered list.

## Requirements

- Windows operating system.
- Python 3.x.
- Project Zomboid installed.
- At least one existing save.

## Installation

1. Download or clone this repository.
2. Make sure Python 3.x is installed.
3. Run the script using:

```bash
python GMLPZ.py
```

## Usage

1. Launch the script.
2. Select your game mode from the available list.
3. Select one of the available saves.
4. The script will read the save's `mods.txt` file.
5. The installed mods will be displayed in an ordered list.

## Supported Game Modes

| Game Mode | Build 41 | Build 42 |
|---|:---:|:---:|
| Apocalypse | Yes | Yes |
| Outbreak | No | Yes |
| Rising | No | Yes |
| Extinction | No | Yes |
| Survivor | Yes | No |
| Builder | Yes | No |
| Sandbox | Yes | Yes |

## Compatibility

**Operating System:** Windows only.

The script uses the default Project Zomboid save directory:

```text
C:/Users/<username>/Zomboid/Saves/
```

Custom save locations are not supported.

## Version

**Project Zomboid Build 41 & Build 42 – Windows Version**