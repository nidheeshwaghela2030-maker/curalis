"""
Training script for Curalis AI
Downloads free datasets from Kaggle and Hugging Face to train the ML models.
"""

import os
import sys
from pathlib import Path

# Add backend and backend/ml to sys.path
root_dir = Path(__file__).parent
sys.path.append(str(root_dir / "backend"))
sys.path.append(str(root_dir / "backend" / "ml"))

from ml_engine import train_and_save

def main():
    print("🚀 Starting Curalis AI Machine Learning Training...")
    sys.stdout.flush()
    print("📊 This process will download free healthcare datasets from Kaggle and Hugging Face.")
    sys.stdout.flush()
    print("⏳ This may take several minutes depending on your internet connection...")
    sys.stdout.flush()
    
    try:
        # Force training to ensure it actually trains
        model_path = root_dir / "data" / "curalis_model.joblib"
        print(f"🔄 Training and saving to {model_path}...")
        sys.stdout.flush()
        bundle = train_and_save(model_path=model_path, force=True)
        
        print("\n✅ Training Complete!")
        print(f"📁 Model saved to: {model_path}")
        print(f"🧠 Profiles learned: {len(bundle['profiles'])}")
        print(f"🏷️ Symptoms mapped: {len(bundle['symptom_weights'])}")
        
    except Exception as e:
        print(f"\n❌ Training Failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
