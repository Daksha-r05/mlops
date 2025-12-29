#!/usr/bin/env python3
"""
Script to download the football players detection dataset from Roboflow.
This script uses the Roboflow API to download the dataset.
"""

import os
import sys
from pathlib import Path

try:
    from roboflow import Roboflow
except ImportError:
    print("Installing roboflow package...")
    os.system(f"{sys.executable} -m pip install --user roboflow")
    try:
        from roboflow import Roboflow
    except ImportError:
        print("Failed to import roboflow. Please install it manually:")
        print(f"  {sys.executable} -m pip install --user roboflow")
        sys.exit(1)

def download_dataset(api_key=None, workspace="roboflow-jvuqo", project="football-players-detection-3zvbc", version=1):
    """
    Download the football players detection dataset from Roboflow.
    
    Args:
        api_key: Your Roboflow API key (optional, can be set via ROBOFLOW_API_KEY env var)
        workspace: Roboflow workspace name
        project: Project name
        version: Dataset version number
    """
    # Get API key from environment or parameter
    api_key = api_key or os.getenv("ROBOFLOW_API_KEY")
    
    if not api_key:
        print("=" * 60)
        print("Roboflow API Key Required")
        print("=" * 60)
        print("To download this dataset, you need a Roboflow API key.")
        print("\nSteps to get your API key:")
        print("1. Sign up/login at https://roboflow.com")
        print("2. Go to your account settings")
        print("3. Copy your API key")
        print("\nThen either:")
        print("  - Set environment variable: export ROBOFLOW_API_KEY='your-key'")
        print("  - Or pass it as argument to this script")
        print("\nAlternatively, you can manually download the dataset from:")
        print("https://universe.roboflow.com/roboflow-jvuqo/football-players-detection-3zvbc/dataset/1")
        print("and extract it to the 'data' directory.")
        print("=" * 60)
        return False
    
    try:
        # Initialize Roboflow
        rf = Roboflow(api_key=api_key)
        
        # Get the project
        project_obj = rf.workspace(workspace).project(project)
        
        # Get the dataset version
        dataset = project_obj.version(version)
        
        # Download the dataset
        output_dir = Path("data/football-players-detection")
        output_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"Downloading dataset to {output_dir}...")
        dataset.download("yolov8", location=str(output_dir))
        
        print(f"Dataset downloaded successfully to {output_dir}")
        return True
        
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        print("\nIf you don't have an API key, you can manually download the dataset")
        print("from the Roboflow website and place it in the 'data' directory.")
        return False

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Download football players detection dataset from Roboflow")
    parser.add_argument("--api-key", type=str, help="Roboflow API key")
    parser.add_argument("--workspace", type=str, default="roboflow-jvuqo", help="Roboflow workspace")
    parser.add_argument("--project", type=str, default="football-players-detection-3zvbc", help="Project name")
    parser.add_argument("--version", type=int, default=1, help="Dataset version")
    
    args = parser.parse_args()
    
    success = download_dataset(
        api_key=args.api_key,
        workspace=args.workspace,
        project=args.project,
        version=args.version
    )
    
    sys.exit(0 if success else 1)

