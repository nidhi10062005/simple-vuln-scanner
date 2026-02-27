# Simple Vulnerability Scanner

This repository contains a minimal Flask application that wraps `nmap` to perform port/service scans
and report common potential issues.

## Quick Start

### 1. Check if nmap is installed
Run the environment check script:

```bash
python check_nmap.py
```

This will verify that both the `nmap` binary and `python-nmap` package are available.

### 2. Install nmap (if needed)

**Windows:**
- Option A: Run the automated checker
  ```
  install_nmap.bat
  ```
- Option B: Manual installation from https://nmap.org/download.html
  - Download the Windows installer
  - Run it and accept default settings (installs to `C:\Program Files (x86)\Nmap` or `C:\Program Files\Nmap`)
  - Restart VS Code to reload PATH

**macOS:**
```bash
brew install nmap
```

**Linux:**
```bash
sudo apt install nmap
```

### 3. Install Python dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Run the application
```bash
python app.py
```
Browse to http://127.0.0.1:5000 and enter an IP address or hostname to scan.

## VS Code Configuration

The workspace includes a `.vscode/settings.json` that automatically adds common nmap installation paths to the integrated terminal PATH on Windows. If you install nmap to a non-standard location, update the file:

```json
"terminal.integrated.env.windows": {
    "PATH": "${env:PATH};C:\\Your\\Nmap\\Path"
}
```

After updating, restart VS Code.

## Usage

### Web Interface
1. Start the app: `python app.py`
2. Open http://127.0.0.1:5000
3. Enter target IP/hostname and click "Scan"

### Command Line
Scan directly without the web UI:

```bash
python scanner.py 192.168.1.1
```

Returns a plain text summary of open ports and potential issues.

### Unit Tests
Verify error handling with `pytest`:

```bash
python -m pytest -q
```

## Notes

- The scanner performs service/version detection (`-sV`) which may require elevated privileges on some hosts
- Results are for demonstration only; do not rely on this tool for real security assessments
- Common vulnerability mappings are defined in `scanner.py` and can be extended

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "nmap binary was not found" | Run `python check_nmap.py` to diagnose; install nmap if missing |
| "python-nmap package not installed" | Run `pip install python-nmap` |
| PATH not updating in VS Code terminal | Close and reopen VS Code after installing nmap |
