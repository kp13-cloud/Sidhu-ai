# Sidhu AI - Autonomous Terminal Assistant

Sidhu AI is a powerful, interactive Python-based terminal AI assistant designed for Termux and Linux environments. It features custom ASCII art banners, interactive chat handling, persistent memory, and modular security/utility tools integrations.

## Features

- **Interactive Terminal Assistant**: Rich colored CLI interface with custom banners and responsive chat loops.
- **Modular Tool Integration**: Built-in orchestration for security recon, passvault, ADB utilities, and visitor/police tracers.
- **Persistent Memory**: Remembers user preferences, project facts, and context across sessions.
- **Termux & Linux Ready**: Optimized for mobile and desktop terminal environments with shortcut scripts.

---

## Files Included

- `sidhu_ai.py`: Core application script for Sidhu AI.
- `sidhu_ai_shortcut.sh`: Quick launcher script.
- Various security and reconnaissance tool modules (`passvault.py`, `nexus_recon.py`, `police_tracer_tool.py`, etc.).

---

## Disclaimer

> **WARNING:** This tool is created strictly for **educational purposes, personal productivity, and authorized testing**. Use responsibly.

---

## Installation & Usage

### Prerequisites
Make sure you have Python 3 and required packages installed.

```bash
git clone https://github.com/kp13-cloud/sidhu-ai.git
cd sidhu-ai
pip install -r requirements.txt # or install required modules (e.g., requests, pyfiglet)
```

### Running the Tool
```python
python3 sidhu_ai.py
```
Triggering fresh commit to force GitHub Actions build...
