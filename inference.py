#!/usr/bin/env python3
"""
Inference script for Football Players Detection using trained YOLOv8 model.
This script runs inference on images or videos using a trained model.
"""

import os
from pathlib import Path
from ultralytics import YOLO
import argparse

def run_inference(
    model_path,
    source,
    conf=0.25,
    save=True,
    show=False,
    save_txt=False,
    save_conf=False,
):
    """
    Run inference on images or videos using a trained YOLOv8 model.
    
    Args:
        model_path: Path to the trained model weights (.pt file)
        source: Path to image, video, or directory of images
        conf: Confidence threshold (0-1)
        save: Whether to save results
        show: Whether to display results (requires display)
        save_txt: Whether to save results as text files
        save_conf: Whether to save confidence scores in text files
    """
    # Check if model exists
    model_file = Path(model_path)
    if not model_file.exists():
        print(f"Error: Model file not found: {model_path}")
        print("\nAvailable models:")
        # Check for common model locations
        runs_dir = Path("runs/detect")
        if runs_dir.exists():
            for model_dir in runs_dir.iterdir():
                weights_dir = model_dir / "weights"
                if weights_dir.exists():
                    best_model = weights_dir / "best.pt"
                    if best_model.exists():
                        print(f"  - {best_model}")
        return False
    
    print("=" * 60)
    print("Football Players Detection - Inference")
    print("=" * 60)
    print(f"Model: {model_path}")
    print(f"Source: {source}")
    print(f"Confidence threshold: {conf}")
    print("=" * 60)
    print()
    
    # Load the trained model
    model = YOLO(str(model_path))
    
    # Run inference
    results = model.predict(
        source=source,
        conf=conf,
        save=save,
        show=show,
        save_txt=save_txt,
        save_conf=save_conf,
    )
    
    print()
    print("=" * 60)
    print("Inference completed!")
    print("=" * 60)
    if save:
        print(f"Results saved to: runs/detect/predict")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run inference with trained YOLOv8 model")
    parser.add_argument("--model", type=str, required=True,
                        help="Path to trained model weights (.pt file)")
    parser.add_argument("--source", type=str, required=True,
                        help="Path to image, video, or directory")
    parser.add_argument("--conf", type=float, default=0.25,
                        help="Confidence threshold (0-1)")
    parser.add_argument("--save", action="store_true", default=True,
                        help="Save results")
    parser.add_argument("--show", action="store_true",
                        help="Display results (requires display)")
    parser.add_argument("--save-txt", action="store_true",
                        help="Save results as text files")
    parser.add_argument("--save-conf", action="store_true",
                        help="Save confidence scores in text files")
    
    args = parser.parse_args()
    
    success = run_inference(
        model_path=args.model,
        source=args.source,
        conf=args.conf,
        save=args.save,
        show=args.show,
        save_txt=args.save_txt,
        save_conf=args.save_conf,
    )
    
    exit(0 if success else 1)

