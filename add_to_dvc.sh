#!/bin/bash
# Script to add the dataset to DVC after manual download

set -e

echo "Adding dataset to DVC tracking..."

# Check if dataset directory exists
if [ ! -d "data/football-players-detection" ]; then
    echo "Error: Dataset directory not found at data/football-players-detection"
    echo "Please download the dataset first and extract it to that location."
    exit 1
fi

# Check if directory is empty
if [ ! "$(ls -A data/football-players-detection)" ]; then
    echo "Error: Dataset directory is empty"
    echo "Please download the dataset first and extract it to data/football-players-detection/"
    exit 1
fi

# Add to DVC
echo "Adding dataset to DVC..."
dvc add data/football-players-detection

echo ""
echo "✅ Dataset added to DVC tracking!"
echo ""
echo "Next steps:"
echo "1. Review the changes: git status"
echo "2. Commit the DVC files:"
echo "   git add data/football-players-detection.dvc .gitignore"
echo "   git commit -m 'Add football players detection dataset with DVC'"
echo "3. (Optional) Set up remote storage: dvc remote add -d myremote <remote-url>"
echo "4. (Optional) Push to remote: dvc push"

