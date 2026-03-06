from teachable_machine_lite import TeachableMachineLite
import numpy as np
from PIL import Image

def analyze_capture(img_file):
    """Light-weight AI recognition using Teachable Machine Lite."""
    model_path = "keras_model.h5"
    labels_path = "labels.txt"
    
    # Initializing the lite engine
    tm_model = TeachableMachineLite(model_path=model_path, labels_path=labels_path)
    
    image = Image.open(img_file).convert("RGB")
    results = tm_model.classify_frame(image)
    
    # Returns the highest confidence label
    return results['label']