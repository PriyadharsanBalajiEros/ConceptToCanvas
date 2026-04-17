import sys
print("Importing torch...")
import torch
print("Importing marker...")
try:
    from marker.converters.pdf import PdfConverter
    from marker.models import create_model_dict
    print("Marker imports successful")
    print("Creating model dict...")
    artifact_dict = create_model_dict()
    print("Model dict created")
except Exception as e:
    print(f"Error: {e}")
