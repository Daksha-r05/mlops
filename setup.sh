#!/bin/bash
# Setup script for downloading and tracking the football players detection dataset with DVC

set -e

echo "=========================================="
echo "Football Players Detection Dataset Setup"
echo "=========================================="
echo ""

# Check if DVC is installed
if ! command -v dvc &> /dev/null; then
    echo "DVC is not installed. Installing..."
    pip install dvc
fi

# Check if roboflow is installed
if ! python -c "import roboflow" 2>/dev/null; then
    echo "Roboflow package is not installed. Installing..."
    pip install roboflow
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
python download_dataset.py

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

