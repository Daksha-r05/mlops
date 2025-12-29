#!/bin/bash
# Setup script for downloading and tracking the football players detection dataset with DVC

set -e

# Get the script's directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Detect Python executable (prefer venv's python if in venv or local venv exists)
VENV_PYTHON=""
if [ -n "$VIRTUAL_ENV" ]; then
    # Use the activated virtual environment
    if [ -f "$VIRTUAL_ENV/bin/python" ]; then
        VENV_PYTHON="$VIRTUAL_ENV/bin/python"
    elif [ -f "$VIRTUAL_ENV/bin/python3" ]; then
        VENV_PYTHON="$VIRTUAL_ENV/bin/python3"
    fi
elif [ -f "$SCRIPT_DIR/venv/bin/python" ]; then
    # Check for local venv directory
    VENV_PYTHON="$SCRIPT_DIR/venv/bin/python"
elif [ -f "$SCRIPT_DIR/venv/bin/python3" ]; then
    VENV_PYTHON="$SCRIPT_DIR/venv/bin/python3"
fi

if [ -n "$VENV_PYTHON" ]; then
    PYTHON_CMD="$VENV_PYTHON"
    echo "Using virtual environment Python: $PYTHON_CMD"
else
    # Not in venv, use python3
    if command -v python3 &> /dev/null; then
        PYTHON_CMD=python3
    elif command -v python &> /dev/null; then
        PYTHON_CMD=python
    else
        echo "Error: Python not found. Please install Python 3."
        exit 1
    fi
fi

# Use Python's pip module to ensure we use the correct pip
PIP_CMD="$PYTHON_CMD -m pip"

echo "=========================================="
echo "Football Players Detection Dataset Setup"
echo "=========================================="
echo ""

# Check if DVC is installed
if ! command -v dvc &> /dev/null; then
    echo "DVC is not installed. Installing..."
    $PIP_CMD install dvc
fi

# Check if roboflow is installed
echo "Checking for roboflow with: $PYTHON_CMD"
if $PYTHON_CMD -c "import roboflow" >/dev/null 2>&1; then
    echo "Roboflow package is already installed."
else
    echo "Roboflow package is not installed. Installing..."
    $PIP_CMD install roboflow
fi

# Check for API key
if [ -z "$ROBOFLOW_API_KEY" ]; then
    echo ""
    echo "⚠️  ROBOFLOW_API_KEY environment variable is not set."
    echo ""
    echo "To download the dataset, you need a Roboflow API key:"
    echo "1. Sign up/login at https://roboflow.com"
    echo "2. Go to account settings and copy your API key"
    echo "3. Set it as: export ROBOFLOW_API_KEY='your-key'"
    echo ""
    read -p "Do you want to continue with manual download? (y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Exiting. Please set ROBOFLOW_API_KEY and run this script again."
        exit 1
    fi
fi

# Create data directory
mkdir -p data

# Download dataset
echo ""
echo "Downloading dataset..."
$PYTHON_CMD download_dataset.py

# Check if dataset was downloaded
if [ -d "data/football-players-detection" ] && [ "$(ls -A data/football-players-detection)" ]; then
    echo ""
    echo "✅ Dataset downloaded successfully!"
    echo ""
    echo "Adding dataset to DVC..."
    dvc add data/football-players-detection
    
    echo ""
    echo "✅ Dataset added to DVC tracking!"
    echo ""
    echo "Next steps:"
    echo "1. Review the changes: git status"
    echo "2. Commit the DVC files: git add data/football-players-detection.dvc .gitignore && git commit -m 'Add dataset with DVC'"
    echo "3. (Optional) Set up remote storage: dvc remote add -d myremote <remote-url>"
    echo "4. (Optional) Push to remote: dvc push"
else
    echo ""
    echo "⚠️  Dataset directory is empty or not found."
    echo "Please download the dataset manually and place it in data/football-players-detection/"
    echo "Then run: dvc add data/football-players-detection"
fi

echo ""
echo "Setup complete!"

