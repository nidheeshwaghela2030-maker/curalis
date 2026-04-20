import sys
import os
from pathlib import Path

print(f"Python version: {sys.version}")
print(f"Current directory: {os.getcwd()}")
print(f"PYTHONPATH: {os.environ.get('PYTHONPATH')}")

try:
    import kagglehub
    print("✅ kagglehub imported successfully")
except ImportError as e:
    print(f"❌ kagglehub import failed: {e}")

try:
    import datasets
    print("✅ datasets imported successfully")
except ImportError as e:
    print(f"❌ datasets import failed: {e}")

try:
    from backend.ml.ml_engine import train_and_save
    print("✅ ml_engine imported successfully")
except ImportError as e:
    print(f"❌ ml_engine import failed: {e}")
except Exception as e:
    print(f"❌ ml_engine import error: {e}")
