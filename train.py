#!/usr/bin/env python3
"""
Training script for Football Players Detection using YOLOv8.
This script trains a YOLOv8 model on the football players detection dataset.
"""

import os
from pathlib import Path
from ultralytics import YOLO

def train_model(
    data_yaml="data/football-players-detection/data.yaml",
    model_size="n",  # n, s, m, l, x (nano, small, medium, large, xlarge)
    epochs=100,
    imgsz=640,
    batch=16,
    device=None,  # None for auto, 'cpu', 'cuda', or 'mps' for Apple Silicon
    project="runs/detect",
    name="football-players-detection",
):
    """
    Train a YOLOv8 model on the football players detection dataset.
    
    Args:
        data_yaml: Path to the data.yaml file
        model_size: YOLOv8 model size (n, s, m, l, x)
        epochs: Number of training epochs
        imgsz: Image size for training
        batch: Batch size
        device: Device to use for training (None for auto-detection)
        project: Project directory for saving results
        name: Name for this training run
    """
    # Check if data.yaml exists
    data_path = Path(data_yaml)
    if not data_path.exists():
        print(f"Error: {data_yaml} not found!")
        print("Make sure you have downloaded the dataset first.")
        print("Run: ./setup.sh or python download_dataset.py")
        return False
    
    # Auto-detect device if not specified
    if device is None:
        import torch
        if torch.backends.mps.is_available():
            device = "mps"  # Apple Silicon GPU
        elif torch.cuda.is_available():
            device = "cuda"  # NVIDIA GPU
        else:
            device = "cpu"
    
    print("=" * 60)
    print("Football Players Detection - YOLOv8 Training")
    print("=" * 60)
    print(f"Dataset: {data_yaml}")
    print(f"Model: YOLOv8{model_size}")
    print(f"Epochs: {epochs}")
    print(f"Image size: {imgsz}")
    print(f"Batch size: {batch}")
    print(f"Device: {device}")
    print("=" * 60)
    print()
    
    # Load a YOLOv8 model
    model = YOLO(f"yolov8{model_size}.pt")  # Load a pretrained model
    
    # Train the model
    results = model.train(
        data=str(data_path),
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        device=device,
        project=project,
        name=name,
        save=True,
        plots=True,
    )
    
    print()
    print("=" * 60)
    print("Training completed!")
    print("=" * 60)
    print(f"Results saved to: {project}/{name}")
    print(f"Best model: {project}/{name}/weights/best.pt")
    print(f"Last model: {project}/{name}/weights/last.pt")
    print()
    print("To use the trained model for inference:")
    print(f"  model = YOLO('{project}/{name}/weights/best.pt')")
    print(f"  results = model('path/to/image.jpg')")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Train YOLOv8 model on football players detection dataset")
    parser.add_argument("--data", type=str, default="data/football-players-detection/data.yaml",
                        help="Path to data.yaml file")
    parser.add_argument("--model", type=str, default="n", choices=["n", "s", "m", "l", "x"],
                        help="YOLOv8 model size (n=nano, s=small, m=medium, l=large, x=xlarge)")
    parser.add_argument("--epochs", type=int, default=100, help="Number of training epochs")
    parser.add_argument("--imgsz", type=int, default=640, help="Image size for training")
    parser.add_argument("--batch", type=int, default=16, help="Batch size")
    parser.add_argument("--device", type=str, default=None,
                        help="Device to use (None=auto, cpu, cuda, mps)")
    parser.add_argument("--project", type=str, default="runs/detect",
                        help="Project directory for saving results")
    parser.add_argument("--name", type=str, default="football-players-detection",
                        help="Name for this training run")
    
    args = parser.parse_args()
    
    success = train_model(
        data_yaml=args.data,
        model_size=args.model,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
        project=args.project,
        name=args.name,
    )
    
    exit(0 if success else 1)

