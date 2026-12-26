# Task 2: Simulate Firmware
Simulated sensor monitor using synthetic data.

Tools: Python, VS Code. AI help: Claude.
Run: python firmware.py

Logic:
- NORMAL: value is not above threshold
- ALARM: value is above threshold
- FAULT: value or threshold is missing or not a number
Each sensor type remembers its last state (START at first).

Workflow: practice-data.csv -> firmware.py -> output.txt
Built on Task 1. Units: voltage V, current A, temperature C (assumed).

Limitations: no real hardware; only one state per sensor type.

Tests: see validation.csv