import os
import shutil

# Get the directory where this Python file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Define source and destination using absolute paths
source_folder = os.path.join(BASE_DIR, "source_folder")
destination_folder = os.path.join(BASE_DIR, "jpg_files")

# Check if source folder exists
if not os.path.exists(source_folder):
    print("ERROR: source_folder not found!")
    print("Expected location:", source_folder)
    exit()

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)

# Move .jpg files
for file_name in os.listdir(source_folder):
    if file_name.lower().endswith(".jpg"):
        shutil.move(
            os.path.join(source_folder, file_name),
            os.path.join(destination_folder, file_name)
        )

print("All .jpg files moved successfully!")
import os
import shutil

# Get the directory where this Python file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Define source and destination using absolute paths
source_folder = os.path.join(BASE_DIR, "source_folder")
destination_folder = os.path.join(BASE_DIR, "jpg_files")

# Check if source folder exists
if not os.path.exists(source_folder):
    print("ERROR: source_folder not found!")
    print("Expected location:", source_folder)
    exit()

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)

# Move .jpg files
for file_name in os.listdir(source_folder):
    if file_name.lower().endswith(".jpg"):
        shutil.move(
            os.path.join(source_folder, file_name),
            os.path.join(destination_folder, file_name)
        )

print("All .jpg files moved successfully!")

