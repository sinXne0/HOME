#!/bin/bash
# HOME/DARKSEC Launch Script

echo "Starting HOME/DARKSEC..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.7 or higher."
    exit 1
fi

# Check if colorama is installed, offer to install if not
if ! python3 -c "import colorama" &> /dev/null; then
    echo "Notice: colorama not found (optional for enhanced visuals)"
    echo "Install with: pip install colorama"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 0
    fi
fi

# Launch the game
python3 home_darksec.py
