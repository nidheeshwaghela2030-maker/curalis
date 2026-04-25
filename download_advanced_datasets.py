import os
import json
import requests
from pathlib import Path

# Directories
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

# Restricted Dataset Paths (Require manual download / Credentials)
MIMIC_DIR = RAW_DIR / "mimic-iv"
EICU_DIR = RAW_DIR / "eicu"
SNOMED_DIR = RAW_DIR / "snomed_ct"
OMOP_DIR = RAW_DIR / "omop"

def setup_directories():
    """Ensure data directories exist."""
    print("Setting up dataset directories...")
    for directory in [DATA_DIR, RAW_DIR, PROCESSED_DIR, MIMIC_DIR, EICU_DIR, SNOMED_DIR, OMOP_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
    print("Directories ready.")

def download_medlineplus():
    """Download MedlinePlus Health Topics XML."""
    print("Downloading MedlinePlus Health Topics XML...")
    url = "https://medlineplus.gov/xml/mplus_topics_2024-04-23.xml" # Or current latest URL
    dest = RAW_DIR / "medlineplus_topics.xml"
    if not dest.exists():
        try:
            # We would normally stream this because XML can be big
            response = requests.get(url, stream=True)
            if response.status_code == 200:
                with open(dest, "wb") as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print("MedlinePlus downloaded.")
            else:
                print(f"Failed to download MedlinePlus, status: {response.status_code}")
        except Exception as e:
            print(f"Error downloading MedlinePlus: {e}")
    else:
        print("MedlinePlus already downloaded.")

def setup_openfda():
    """Setup instruction/api placeholder for openFDA Adverse Events."""
    print("Setting up openFDA query capabilities...")
    # openFDA is accessed mostly via API, but large JSON downloads are available.
    # We will build an API wrapper in another python file.
    readme = RAW_DIR / "openfda_readme.txt"
    readme_content = "To query openFDA for adverse events, use the API wrapper or download the latest zipped JSON sets from https://open.fda.gov/apis/drug/event/download/"
    with open(readme, "w") as f:
        f.write(readme_content)
    print("openFDA capabilities initialized.")

def setup_physionet_instructions():
    """Create readme files for PhysioNet datasets."""
    print("Setting up PhysioNet & UMLS credential instructions...")
    mimic_readme = MIMIC_DIR / "README.txt"
    with open(mimic_readme, "w") as f:
        f.write("MIMIC-IV is a credentialed dataset. Please download it from PhysioNet (https://physionet.org/content/mimiciv/) and place the CSVs here.")
    
    eicu_readme = EICU_DIR / "README.txt"
    with open(eicu_readme, "w") as f:
        f.write("eICU is a credentialed dataset. Please download it from PhysioNet (https://physionet.org/content/eicu-crd/) and place the CSVs here.")

    snomed_readme = SNOMED_DIR / "README.txt"
    with open(snomed_readme, "w") as f:
        f.write("SNOMED CT requires UMLS licensing. Please download standard RF2 release files and place them here.")

    print("PhysioNet & UMLS instructions created.")

def main():
    print("Initializing Curalis Advanced Datasets Integration...")
    setup_directories()
    download_medlineplus()
    setup_openfda()
    setup_physionet_instructions()
    print("Advanced Dataset Setup Complete!")

if __name__ == "__main__":
    main()
