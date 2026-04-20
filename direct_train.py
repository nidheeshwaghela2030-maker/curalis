import sys
import os
from pathlib import Path

# Add paths
root_dir = Path(__file__).parent
backend_path = root_dir / "backend"
ml_path = root_dir / "backend" / "ml"
sys.path.extend([str(backend_path), str(ml_path)])

from ml_engine import train_and_save

print("Starting training directly...")
try:
    bundle = train_and_save(force=True)
    print("Training complete!")
    print(f"Model saved to: {bundle['model_path'] if 'model_path' in bundle else 'default path'}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
