#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python_ready() {
    command -v python3 >/dev/null 2>&1 && python3 -c 'import sys; assert sys.version_info >= (3, 10)' 2>/dev/null
}

if ! python_ready; then
    echo "Python 3.10+ is required. Attempting to install Python."
    if command -v brew >/dev/null 2>&1; then
        brew install python || { echo "Homebrew failed. Check permissions and retry."; exit 1; }
    elif command -v apt-get >/dev/null 2>&1; then
        if [ "$(id -u)" -eq 0 ]; then prefix=""; elif command -v sudo >/dev/null 2>&1; then prefix="sudo"; else
            echo "Installing Python requires administrator access and sudo. Install Python 3.10+ and retry."
            exit 1
        fi
        $prefix apt-get update && $prefix apt-get install -y python3 || { echo "apt-get failed. Check permissions and retry."; exit 1; }
    elif command -v dnf >/dev/null 2>&1; then
        if [ "$(id -u)" -eq 0 ]; then prefix=""; elif command -v sudo >/dev/null 2>&1; then prefix="sudo"; else
            echo "Installing Python requires administrator access and sudo. Install Python 3.10+ and retry."
            exit 1
        fi
        $prefix dnf install -y python3 || { echo "dnf failed. Check permissions and retry."; exit 1; }
    else
        echo "No supported package manager found. Install Python 3.10+ from https://www.python.org/downloads/ and retry."
        exit 1
    fi
    if ! python_ready; then
        echo "Python 3.10+ is still unavailable. Install a supported version and retry."
        exit 1
    fi
fi

python3 "$root/tools/install_skills.py"
python3 "$root/tools/start_project.py"
python3 "$root/ferramentas/estimar_duracao.py" "$root/examples/speech.txt"
echo "Installation and duration example completed."
