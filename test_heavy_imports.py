print("Importing torch...")
import torch
print(f"torch version: {torch.__version__}")

print("Importing transformers...")
import transformers
print(f"transformers version: {transformers.__version__}")

print("Importing datasets...")
import datasets
print(f"datasets version: {datasets.__version__}")

print("Importing kagglehub...")
import kagglehub
print(f"kagglehub version: {kagglehub.dataset_download('abhishekgodara/symptoms-to-diseases')}")

print("All heavy imports done!")
