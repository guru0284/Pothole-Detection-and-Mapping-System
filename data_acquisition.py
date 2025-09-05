import os

def load_images(folder_path="input_data"):
    # Return list of image file paths from input_data file names
    return [os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith('.jpg') or f.endswith('.png')]
