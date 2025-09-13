import os

# Paths to your datasets
dataset_paths = {
    "RVP": r"H:\aiml_pro\datasets\rvp",
    "ID": r"H:\aiml_pro\datasets\id",
    "HAND4": r"H:\aiml_pro\datasets\hand"
}

# Dictionary to store file lists
files = {}

for name, path in dataset_paths.items():
    files[name] = []
    # Walk through all subfolders
    for root, dirs, filenames in os.walk(path):
        for f in filenames:
            # include .tif files
            if f.lower().endswith(('.png', '.jpg', '.jpeg', '.tiff', '.tif', '.pdf')):
                files[name].append(os.path.join(root, f))

# Check how many files were found
for name in files:
    print(f"{name} dataset has {len(files[name])} files")
