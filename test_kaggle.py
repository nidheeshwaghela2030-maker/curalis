import kagglehub
import sys
from pathlib import Path

def test_download():
    print("Testing Kaggle download...")
    try:
        path = kagglehub.dataset_download("abhishekgodara/symptoms-to-diseases")
        print(f"✅ Successfully downloaded to: {path}")
    except Exception as e:
        print(f"❌ Download failed: {e}")

if __name__ == "__main__":
    test_download()
