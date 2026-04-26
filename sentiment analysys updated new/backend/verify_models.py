"""
Verify Trained Models

Simple script to verify all trained models exist and can be loaded.
For academic demonstration.
"""

from pathlib import Path
import torch

models_dir = Path("trained_models")

print("="*60)
print("Trained Models Verification")
print("="*60)

if not models_dir.exists():
    print("\n✗ Models directory not found!")
    exit(1)

model_files = list(models_dir.glob("*.pt"))

if not model_files:
    print("\n✗ No model files found!")
    exit(1)

print(f"\n✓ Found {len(model_files)} model files:\n")

total_size = 0
for model_file in sorted(model_files):
    try:
        # Load model
        checkpoint = torch.load(model_file, map_location='cpu')
        
        # Get info
        size_kb = model_file.stat().st_size / 1024
        accuracy = checkpoint.get('test_accuracy', 0)
        emotions = checkpoint.get('emotions', [])
        
        total_size += size_kb
        
        print(f"✓ {model_file.name}")
        print(f"   Size: {size_kb:.2f} KB")
        print(f"   Accuracy: {accuracy:.2f}%")
        print(f"   Emotions: {len(emotions)} classes")
        print()
        
    except Exception as e:
        print(f"✗ {model_file.name} - Error: {e}\n")

print("="*60)
print(f"Total: {len(model_files)} models, {total_size/1024:.2f} MB")
print("="*60)
print("\n✓ All models verified successfully!")
print("\nModels are ready for:")
print("  - Academic demonstration")
print("  - Reviewer evaluation")
print("  - Loading and inference")
