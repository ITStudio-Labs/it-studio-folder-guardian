# IT Studio Folder Guardian

Compact SHA-256 folder snapshots to reveal added, missing, modified and uniquely relocated files without storing file contents.

[![More free tools](https://img.shields.io/badge/More%20free%20tools-itstudiosoft.com-2678dd?style=for-the-badge)](https://itstudiosoft.com)

Made by **IT Studio Soft**. Want ready-to-use apps for your business? See our programs at [itstudiosoft.com](https://itstudiosoft.com).

![Screenshot](docs/screenshot.png)

## Features
- Save a lightweight JSON baseline.
- Compare later against the same or another folder.
- Detect unique same-content relocations.
- Incomplete scans fail rather than claim success.

## Run
Python 3.10+ and Tkinter required. Extract the archive and run:
```bash
python app.py
```
On Windows, `start-windows.bat` is a convenience launcher. No installer is included.
All processing is local. A manifest isn't a backup, and the scan isn't atomic. Store snapshots outside the folder and in a trusted location; same-content moves are inferred, not proof of movement.

## Test
```bash
python -m unittest discover -s tests -v
```
Automated engine tests pass on Windows 10 and Linux, and the desktop window was checked on Windows 10.
GitHub Actions is configured for Windows and Linux.

## License
MIT — Copyright © 2026 IT Studio. See LICENSE.
https://itstudiosoft.com

Verification: automated logic tests passed in the development environment; Python Windows GUI and browser rendering were not manually verified.
