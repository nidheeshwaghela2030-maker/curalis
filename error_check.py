#!/usr/bin/env python3
"""
Comprehensive error check for Curalis AI
"""

import sys
import os
from pathlib import Path
import traceback

print("COMPREHENSIVE ERROR CHECK - Curalis AI")
print("=" * 50)

base_path = Path(__file__).parent
errors = []
warnings = []

# Check 1: Import errors in backend files
print("\n1. Checking Backend Import Errors...")
backend_files = [
    "backend/api/enhanced_main.py",
    "backend/ml/enhanced_ml_predictor.py",
    "backend/ml/weighted_scoring_engine.py",
    "backend/utils/config.py"
]

for file_path in backend_files:
    full_path = base_path / file_path
    if full_path.exists():
        try:
            # Read file and check for obvious import issues
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for missing imports
            if "from dotenv import load_dotenv" in content:
                print(f"  [WARNING] {file_path} uses dotenv - may need .env file")
                warnings.append(f"{file_path}: dotenv dependency")
            
            if "from healthcare_dataset_integrator import" in content:
                print(f"  [WARNING] {file_path} imports healthcare_dataset_integrator")
                warnings.append(f"{file_path}: healthcare_dataset_integrator dependency")
            
            if "from multi_dataset_ml_trainer import" in content:
                print(f"  [WARNING] {file_path} imports multi_dataset_ml_trainer")
                warnings.append(f"{file_path}: multi_dataset_ml_trainer dependency")
                
        except Exception as e:
            print(f"  [ERROR] {file_path}: {e}")
            errors.append(f"{file_path}: {e}")

# Check 2: Missing dependencies
print("\n2. Checking Missing Dependencies...")
required_packages = [
    "fastapi", "uvicorn", "python-dotenv", "scikit-learn", 
    "pandas", "numpy", "transformers", "torch"
]

missing_packages = []
for package in required_packages:
    try:
        __import__(package.replace("-", "_"))
        print(f"  [OK] {package}")
    except ImportError:
        print(f"  [MISSING] {package}")
        missing_packages.append(package)
        errors.append(f"Missing package: {package}")

# Check 3: Frontend file issues
print("\n3. Checking Frontend File Issues...")
frontend_files = [
    "frontend/pages/index.html",
    "frontend/pages/symptom-analyzer.html"
]

for file_path in frontend_files:
    full_path = base_path / file_path
    if full_path.exists():
        try:
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for API endpoint references
            if "/api/predict" in content:
                print(f"  [INFO] {file_path} references /api/predict endpoint")
            
            # Check for JavaScript errors
            if "fetch('/api/" in content:
                print(f"  [INFO] {file_path} makes API calls")
                
        except Exception as e:
            print(f"  [ERROR] {file_path}: {e}")
            errors.append(f"{file_path}: {e}")

# Check 4: Configuration issues
print("\n4. Checking Configuration Issues...")
config_files = [
    "config/.env.example",
    "config/requirements.txt"
]

for file_path in config_files:
    full_path = base_path / file_path
    if full_path.exists():
        print(f"  [OK] {file_path}")
    else:
        print(f"  [MISSING] {file_path}")
        warnings.append(f"Missing config: {file_path}")

# Check 5: Backend startup issues
print("\n5. Checking Backend Startup Issues...")
try:
    # Try to import main backend file
    sys.path.append(str(base_path / "backend"))
    sys.path.append(str(base_path / "backend" / "api"))
    
    # Check if main file can be imported
    main_file = base_path / "backend" / "api" / "enhanced_main.py"
    if main_file.exists():
        print("  [INFO] enhanced_main.py exists")
        # Check for obvious syntax errors
        try:
            with open(main_file, 'r') as f:
                content = f.read()
            compile(content, str(main_file), 'exec')
            print("  [OK] enhanced_main.py syntax is valid")
        except SyntaxError as e:
            print(f"  [ERROR] Syntax error in enhanced_main.py: {e}")
            errors.append(f"Syntax error: {e}")
            
except Exception as e:
    print(f"  [ERROR] Backend check failed: {e}")
    errors.append(f"Backend: {e}")

# Check 6: Data file issues
print("\n6. Checking Data File Issues...")
data_files = [
    "data/enhanced_diseases.json",
    "data/enhanced_synonyms.json"
]

for file_path in data_files:
    full_path = base_path / file_path
    if full_path.exists():
        try:
            import json
            with open(full_path, 'r') as f:
                json.load(f)
            print(f"  [OK] {file_path} (valid JSON)")
        except json.JSONDecodeError as e:
            print(f"  [ERROR] {file_path}: Invalid JSON - {e}")
            errors.append(f"JSON error in {file_path}: {e}")
        except Exception as e:
            print(f"  [ERROR] {file_path}: {e}")
            errors.append(f"{file_path}: {e}")
    else:
        print(f"  [MISSING] {file_path}")
        warnings.append(f"Missing data: {file_path}")

# Summary
print("\n" + "=" * 50)
print("ERROR SUMMARY")
print("=" * 50)

if errors:
    print(f"\n🚨 CRITICAL ERRORS ({len(errors)}):")
    for i, error in enumerate(errors, 1):
        print(f"  {i}. {error}")
else:
    print("\n✅ NO CRITICAL ERRORS FOUND")

if warnings:
    print(f"\n⚠️  WARNINGS ({len(warnings)}):")
    for i, warning in enumerate(warnings, 1):
        print(f"  {i}. {warning}")
else:
    print("\n✅ NO WARNINGS FOUND")

# Recommendations
print("\n" + "=" * 50)
print("RECOMMENDATIONS")
print("=" * 50)

if missing_packages:
    print("\n📦 Install missing packages:")
    print("pip install " + " ".join(missing_packages))

if "dotenv" in str(warnings):
    print("\n🔧 Create .env file:")
    print("cp config/.env.example .env")

if any("healthcare_dataset_integrator" in w for w in warnings):
    print("\n🏥 Healthcare datasets may not be initialized")
    print("Run: python -c \"from healthcare_dataset_integrator import initialize_healthcare_datasets; initialize_healthcare_datasets()\"")

print("\n🚀 To start the server:")
print("cd backend/api")
print("python enhanced_main.py")

print("\n" + "=" * 50)
