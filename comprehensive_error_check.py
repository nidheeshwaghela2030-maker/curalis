#!/usr/bin/env python3
"""
Comprehensive Error Recheck for Curalis AI
Thorough validation of all system components
"""

import sys
import os
import json
import requests
from pathlib import Path
import subprocess
import time

print("COMPREHENSIVE ERROR RECHECK - Curalis AI")
print("=" * 60)

base_path = Path(__file__).parent
errors = []
warnings = []
passed = []

# Check 1: Server Status
print("\n1. CHECKING SERVER STATUS...")
try:
    response = requests.get("http://localhost:8000/health", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"  [OK] Server is running: {data.get('status', 'unknown')}")
        passed.append("Server health check")
    else:
        print(f"  [ERROR] Server returned status: {response.status_code}")
        errors.append(f"Server status: {response.status_code}")
except requests.exceptions.ConnectionError:
    print("  [ERROR] Server is not running or not accessible")
    errors.append("Server not running")
except Exception as e:
    print(f"  [ERROR] Server check failed: {e}")
    errors.append(f"Server check: {e}")

# Check 2: API Endpoints
print("\n2. CHECKING API ENDPOINTS...")
endpoints = [
    ("/", "Root endpoint"),
    ("/health", "Health check"),
    ("/api/model/statistics", "Model statistics"),
    ("/api/symptoms/suggestions?q=fe", "Symptom suggestions")
]

for endpoint, description in endpoints:
    try:
        response = requests.get(f"http://localhost:8000{endpoint}", timeout=5)
        if response.status_code == 200:
            print(f"  [OK] {description}: {response.status_code}")
            passed.append(f"Endpoint: {endpoint}")
        else:
            print(f"  [ERROR] {description}: {response.status_code}")
            errors.append(f"Endpoint {endpoint}: {response.status_code}")
    except Exception as e:
        print(f"  [ERROR] {description}: {e}")
        errors.append(f"Endpoint {endpoint}: {e}")

# Check 3: Prediction API
print("\n3. CHECKING PREDICTION API...")
try:
    test_cases = [
        {"symptoms": "fever headache", "expected": "success"},
        {"symptoms": "chest pain", "expected": "emergency"},
        {"symptoms": "", "expected": "error"}
    ]
    
    for i, case in enumerate(test_cases):
        try:
            response = requests.post(
                "http://localhost:8000/api/predict",
                json=case,
                headers={"Content-Type": "application/json"},
                timeout=5
            )
            
            if case["expected"] == "error" and response.status_code == 400:
                print(f"  [OK] Test case {i+1}: Correctly handled empty symptoms")
                passed.append("Prediction error handling")
            elif response.status_code == 200:
                data = response.json()
                if case["expected"] == "emergency" and data.get("status") == "emergency":
                    print(f"  [OK] Test case {i+1}: Emergency detection working")
                    passed.append("Emergency detection")
                elif case["expected"] == "success":
                    print(f"  [OK] Test case {i+1}: Prediction successful")
                    passed.append("Symptom prediction")
            else:
                print(f"  [ERROR] Test case {i+1}: Unexpected status {response.status_code}")
                errors.append(f"Prediction test {i+1}: {response.status_code}")
                
        except Exception as e:
            print(f"  [ERROR] Test case {i+1}: {e}")
            errors.append(f"Prediction test {i+1}: {e}")
            
except Exception as e:
    print(f"  [ERROR] Prediction API check failed: {e}")
    errors.append(f"Prediction API: {e}")

# Check 4: File Structure
print("\n4. CHECKING FILE STRUCTURE...")
required_files = [
    "backend/api/simple_main.py",
    "frontend/pages/index.html",
    "frontend/pages/symptom-analyzer.html",
    ".env",
    "config/requirements.txt",
    "data/enhanced_diseases.json",
    "data/enhanced_synonyms.json"
]

for file_path in required_files:
    full_path = base_path / file_path
    if full_path.exists():
        print(f"  [OK] {file_path}")
        passed.append(f"File: {file_path}")
    else:
        print(f"  [ERROR] Missing file: {file_path}")
        errors.append(f"Missing file: {file_path}")

# Check 5: Python Dependencies
print("\n5. CHECKING PYTHON DEPENDENCIES...")
required_packages = [
    "fastapi", "uvicorn", "python-dotenv", "scikit-learn", 
    "pandas", "numpy", "requests"
]

for package in required_packages:
    try:
        __import__(package.replace("-", "_"))
        print(f"  [OK] {package}")
        passed.append(f"Package: {package}")
    except ImportError:
        print(f"  [ERROR] Missing package: {package}")
        errors.append(f"Missing package: {package}")

# Check 6: Data Files Validity
print("\n6. CHECKING DATA FILES VALIDITY...")
data_files = [
    "data/enhanced_diseases.json",
    "data/enhanced_synonyms.json"
]

for file_path in data_files:
    full_path = base_path / file_path
    if full_path.exists():
        try:
            with open(full_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"  [OK] {file_path} (valid JSON, {len(data)} items)")
            passed.append(f"Data file: {file_path}")
        except json.JSONDecodeError as e:
            print(f"  [ERROR] {file_path}: Invalid JSON - {e}")
            errors.append(f"Invalid JSON: {file_path}")
        except Exception as e:
            print(f"  [ERROR] {file_path}: {e}")
            errors.append(f"Data file error: {file_path}")

# Check 7: Frontend Files
print("\n7. CHECKING FRONTEND FILES...")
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
            
            # Check for API references
            if "/api/predict" in content:
                print(f"  [OK] {file_path} has API integration")
                passed.append(f"Frontend API: {file_path}")
            else:
                print(f"  [WARNING] {file_path} missing API integration")
                warnings.append(f"No API integration: {file_path}")
                
            # Check for Curalis branding
            if "Curalis" in content:
                print(f"  [OK] {file_path} has proper branding")
                passed.append(f"Branding: {file_path}")
            else:
                print(f"  [WARNING] {file_path} missing branding")
                warnings.append(f"No branding: {file_path}")
                
        except Exception as e:
            print(f"  [ERROR] {file_path}: {e}")
            errors.append(f"Frontend file error: {file_path}")

# Check 8: Configuration
print("\n8. CHECKING CONFIGURATION...")
config_checks = [
    (".env", "Environment file"),
    ("config/requirements.txt", "Requirements file")
]

for file_path, description in config_checks:
    full_path = base_path / file_path
    if full_path.exists():
        print(f"  [OK] {description}")
        passed.append(f"Config: {file_path}")
    else:
        print(f"  [ERROR] Missing {description}")
        errors.append(f"Missing config: {file_path}")

# Check 9: Server Process
print("\n9. CHECKING SERVER PROCESS...")
try:
    # Check if server process is running on port 8000
    result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
    if ':8000' in result.stdout:
        print("  [OK] Server process detected on port 8000")
        passed.append("Server process running")
    else:
        print("  [WARNING] Server process not detected on port 8000")
        warnings.append("Server process not found")
except Exception as e:
    print(f"  [ERROR] Could not check server process: {e}")
    errors.append(f"Process check: {e}")

# Summary
print("\n" + "=" * 60)
print("COMPREHENSIVE ERROR RECHECK SUMMARY")
print("=" * 60)

print(f"\n✅ PASSED CHECKS ({len(passed)}):")
for i, item in enumerate(passed, 1):
    print(f"  {i}. {item}")

if warnings:
    print(f"\n⚠️  WARNINGS ({len(warnings)}):")
    for i, warning in enumerate(warnings, 1):
        print(f"  {i}. {warning}")

if errors:
    print(f"\n❌ ERRORS ({len(errors)}):")
    for i, error in enumerate(errors, 1):
        print(f"  {i}. {error}")
else:
    print("\n🎉 NO ERRORS FOUND!")

# Overall Status
print("\n" + "=" * 60)
if not errors:
    if not warnings:
        print("🏆 PERFECT: All checks passed with no warnings!")
        print("Status: FULLY FUNCTIONAL")
    else:
        print("✅ GOOD: All critical checks passed!")
        print("Status: FUNCTIONAL with minor warnings")
else:
    print("❌ ISSUES FOUND: System needs attention")
    print("Status: NEEDS FIXES")

print("=" * 60)

# Recommendations
if errors:
    print("\n📋 RECOMMENDED ACTIONS:")
    print("1. Fix all critical errors above")
    print("2. Restart server if needed")
    print("3. Verify all dependencies are installed")
elif warnings:
    print("\n📋 RECOMMENDED IMPROVEMENTS:")
    print("1. Address warnings for better functionality")
    print("2. Add missing branding if needed")
    print("3. Enhance API integration")
else:
    print("\n🎉 SYSTEM IS READY FOR PRODUCTION!")
    print("All components are working correctly.")
