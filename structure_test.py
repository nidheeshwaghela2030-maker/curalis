#!/usr/bin/env python3
"""
Structure test for Curalis AI
"""

import sys
import os
from pathlib import Path

print("Testing Curalis AI Structure...")

# Test directory structure
base_path = Path(__file__).parent
required_dirs = [
    "backend",
    "frontend", 
    "backend/api",
    "backend/ml",
    "backend/utils",
    "frontend/pages",
    "data",
    "config",
    "docs",
    "scripts"
]

print("Checking directory structure...")
all_good = True
for dir_path in required_dirs:
    full_path = base_path / dir_path
    if full_path.exists():
        print(f"  [OK] {dir_path}")
    else:
        print(f"  [FAIL] {dir_path} - MISSING")
        all_good = False

# Check key files
key_files = [
    "frontend/pages/index.html",
    "frontend/pages/symptom-analyzer.html",
    "backend/api/enhanced_main.py",
    "backend/ml/enhanced_ml_predictor.py",
    "config/requirements.txt",
    "docs/PROJECT_STRUCTURE.md"
]

print("\nChecking key files...")
for file_path in key_files:
    full_path = base_path / file_path
    if full_path.exists():
        print(f"  [OK] {file_path}")
    else:
        print(f"  [FAIL] {file_path} - MISSING")
        all_good = False

# Test imports
print("\nTesting Python imports...")
try:
    import fastapi
    print("  [OK] FastAPI imported")
except ImportError:
    print("  [FAIL] FastAPI not available")
    all_good = False

try:
    import uvicorn
    print("  [OK] Uvicorn imported")
except ImportError:
    print("  [FAIL] Uvicorn not available")
    all_good = False

# Test file content
print("\nTesting file contents...")
index_file = base_path / "frontend/pages/index.html"
if index_file.exists():
    with open(index_file, 'r', encoding='utf-8') as f:
        content = f.read()
        if "Curalis" in content:
            print("  [OK] Main index.html contains Curalis")
        else:
            print("  [FAIL] Main index.html missing Curalis")
            all_good = False

print("\n" + "="*50)
if all_good:
    print("SUCCESS: All structure tests passed!")
    print("The Curalis AI system is properly organized.")
else:
    print("WARNING: Some structure tests failed.")
    print("Please check the missing items above.")

print("="*50)
