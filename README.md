# Password Security Suite

A Python-based cybersecurity project developed as part of the Unified Mentor internship.

## Project Overview

The Password Security Suite demonstrates basic password security analysis through five modules. It uses sample data and local simulations for educational purposes.

## Features

1. **Dictionary Generator** – Generates sample wordlists with different letter-case variations.
2. **Hash Analyzer** – Generates and analyzes sample SHA-256 hashes.
3. **Brute-Force Simulator** – Demonstrates password guessing using dummy data.
4. **Password Strength Analyzer** – Evaluates password length, character variety and estimated entropy.
5. **Audit Report Generator** – Creates a text-based password security audit report.

## Technologies Used

- Python 3
- hashlib
- math
- string
- datetime
- os
- Kali Linux

## Project Structure

```text
Password-Security-Suite/
├── main.py
├── modules/
├── data/
├── reports/
└── screenshots/
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project directory in a terminal.
4. Run:

```bash
python3 main.py
```

5. Select a module from the displayed menu.

## Ethical Scope

This project uses synthetic sample data and local simulations only. It does not access real user accounts, extract operating-system credentials, or perform attacks against external systems.

## Learning Outcomes

- Understanding password security concepts
- Working with Python modules
- Basic hash analysis
- Password strength evaluation
- Generating security audit reports

## Project Status

Core modules implemented and tested successfully.
