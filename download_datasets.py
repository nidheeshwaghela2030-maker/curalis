import kagglehub
import os
from pathlib import Path

DATASET_HANDLES = {
    "godara": "abhishekgodara/symptoms-to-diseases",
    "itachi": "itachi9604/disease-symptom-description-dataset",
    "healthcare_v2": "kundanbedmutha/healthcare-symptomsdisease-classification-dataset",
}

def download_only():
    print("🚀 Downloading high-value datasets...")
    for key, handle in DATASET_HANDLES.items():
        print(f"📥 Downloading {handle}...")
        path = kagglehub.dataset_download(handle)
        print(f"✅ Saved to {path}")
    print("✨ All datasets downloaded successfully!")

if __name__ == "__main__":
    download_only()
