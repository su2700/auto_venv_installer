#!/usr/bin/env python3
"""
auto_venv_installer.py

A simple utility that:
1. Creates a Python virtual environment (if not exists)
2. Activates it (internally)
3. Installs given Python packages
4. Deactivates automatically

Usage:
    python auto_venv_installer.py package1 package2 ...
Example:
    python auto_venv_installer.py requests numpy
"""

import os
import sys
import subprocess
import venv
from pathlib import Path


def main():
    if len(sys.argv) < 2:
        print("Usage: python auto_venv_installer.py <package1> [package2] ...")
        sys.exit(1)

    packages = sys.argv[1:]
    venv_dir = Path(__file__).resolve().parent / "venv" # use Root directory

    # Step 1: Create venv if missing
    if not venv_dir.exists():
        print("[+] Creating virtual environment...")
        venv.EnvBuilder(with_pip=True).create(venv_dir)
    else:
        print("[*] Virtual environment already exists.")

    # Step 2: Get path to pip inside venv
    pip_path = venv_dir / ("Scripts/pip.exe" if os.name == "nt" else "bin/pip")

    # Step 3: Upgrade pip
    print("[+] Upgrading pip...")
    subprocess.run([str(pip_path), "install", "--upgrade", "pip"], check=True)

    # Step 4: Install packages
    print(f"[+] Installing packages: {' '.join(packages)}")
    subprocess.run([str(pip_path), "install"] + packages, check=True)

    print("\n✅ Done! Installed inside virtual environment: venv/")
    print("To use it manually later:")
    if os.name == "nt":
        print("    venv\\Scripts\\activate")
    else:
        print("    source venv/bin/activate")


if __name__ == "__main__":
    main()
