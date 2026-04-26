"""
Master Training Script

Runs all model training scripts and generates a comprehensive report.
For academic demonstration purposes.
"""

import subprocess
import sys
from pathlib import Path
import time

def run_training_script(script_name):
    """Run a training script and capture output"""
    print(f"\n{'='*70}")
    print(f"Running: {script_name}")
    print(f"{'='*70}\n")
    
    start_time = time.time()
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=False,
            text=True,
            cwd=Path(__file__).parent
        )
        
        elapsed = time.time() - start_time
        
        if result.returncode == 0:
            print(f"\n✓ {script_name} completed successfully in {elapsed:.2f}s")
            return True, elapsed
        else:
            print(f"\n✗ {script_name} failed")
            return False, elapsed
            
    except Exception as e:
        print(f"\n✗ Error running {script_name}: {e}")
        return False, 0


def main():
    """
    Train all models:
    1. Text emotion model
    2. Audio emotion model
    3. Facial emotion model
    4. Quantum models (QPM, QEM, QDMN, QAN, QiMMN)
    """
    print("\n" + "="*70)
    print("ML EMOTION MODELS - MASTER TRAINING SCRIPT")
    print("="*70)
    print("\nThis will train all emotion detection models:")
    print("  1. Text Emotion Model (Feedforward NN)")
    print("  2. Audio Emotion Model (1D CNN)")
    print("  3. Facial Emotion Model (2D CNN)")
    print("  4. Quantum Models (QPM, QEM, QDMN, QAN, QiMMN)")
    print("\n" + "="*70)
    
    training_scripts = [
        "train_text_model.py",
        "train_audio_model.py",
        "train_facial_model.py",
        "train_quantum_models.py"
    ]
    
    results = {}
    total_start = time.time()
    
    for script in training_scripts:
        success, elapsed = run_training_script(script)
        results[script] = {'success': success, 'time': elapsed}
    
    total_elapsed = time.time() - total_start
    
    # Print summary
    print("\n\n" + "="*70)
    print("TRAINING SUMMARY")
    print("="*70)
    
    for script, result in results.items():
        status = "✓ SUCCESS" if result['success'] else "✗ FAILED"
        print(f"{script:30s} - {status:10s} ({result['time']:.2f}s)")
    
    print(f"\nTotal training time: {total_elapsed:.2f}s")
    
    # Check trained models
    models_dir = Path("backend/trained_models")
    if models_dir.exists():
        model_files = list(models_dir.glob("*.pt"))
        print(f"\nTrained models saved: {len(model_files)}")
        for model_file in sorted(model_files):
            size_kb = model_file.stat().st_size / 1024
            print(f"  - {model_file.name:40s} ({size_kb:6.2f} KB)")
    
    print("\n" + "="*70)
    print("All training complete!")
    print("="*70)


if __name__ == "__main__":
    main()
