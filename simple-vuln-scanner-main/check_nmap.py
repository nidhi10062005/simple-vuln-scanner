#!/usr/bin/env python3
"""
check_nmap.py - Verify nmap binary is installed and accessible.

This utility checks if:
1. The nmap binary is available on the system PATH
2. python-nmap package is installed
3. Basic nmap functionality works
"""

import subprocess
import sys
import shutil


def check_nmap_binary():
    """Check if nmap executable is available on PATH."""
    nmap_path = shutil.which('nmap')
    if nmap_path:
        print(f"[OK] nmap binary found: {nmap_path}")
        try:
            result = subprocess.run(['nmap', '--version'], capture_output=True, text=True, timeout=5)
            print(f"     Version: {result.stdout.split()[2]}")
            return True
        except Exception as e:
            print(f"[ERROR] nmap found but failed to execute: {e}")
            return False
    else:
        print("[ERROR] nmap binary not found on PATH")
        return False


def check_python_nmap():
    """Check if python-nmap is installed."""
    try:
        import nmap
        print(f"[OK] python-nmap package is installed")
        return True
    except ImportError:
        print("[ERROR] python-nmap package not installed")
        return False


def main():
    print("\n===== Nmap Environment Check =====\n")
    
    binary_ok = check_nmap_binary()
    pkg_ok = check_python_nmap()
    
    print("\n" + "=" * 35)
    if binary_ok and pkg_ok:
        print("[OK] All checks passed! Scanner should work.")
        return 0
    else:
        print("[ERROR] Some checks failed. Please:")
        if not binary_ok:
            print("  1. Install nmap from https://nmap.org/download.html")
            print("  2. Add nmap to your system PATH")
            print("  3. Restart VS Code")
        if not pkg_ok:
            print("  4. Run: pip install python-nmap")
        return 1


if __name__ == '__main__':
    sys.exit(main())
