# Project: DesignPatternPractise

This repository uses a local virtual environment named `.venv` (created in the project root).

## Prerequisites
- Python 3.x installed (`python3` on PATH)

## Create the virtual environment (if you don't have one)
```bash
cd /home/dell/personal/Learning/DesignPatternPractise
python3 -m venv .venv
```

## Activate the virtual environment
- Bash / Zsh:
```bash
source .venv/bin/activate
```
- Fish:
```fish
source .venv/bin/activate.fish
```
- Windows (PowerShell):
```powershell
.\.venv\Scripts\Activate.ps1
```

## Verify
```bash
python -V
pip -V
```

## Install dependencies
Add a `requirements.txt` in the project root, then:
```bash
pip install -r requirements.txt
```
If you don't have a `requirements.txt`, install packages directly, for example:
```bash
pip install requests
```

## Run an example
From the project root (with the venv activated):
```bash
python ProtoType/proto_type_example_1.py
```

## Deactivate
```bash
deactivate
```

## Remove the virtual environment
```bash
rm -rf .venv
```
