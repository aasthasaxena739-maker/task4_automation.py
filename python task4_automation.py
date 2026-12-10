import os
import shutil

source_folder = "Images"
destination_folder = "New_Images"

# Create destination folder if it does not exist

if not os.path.exists(destination_folder):
   os.mkdir(destination_folder)

# Check source folder

if os.path.exists(source_folder):

   for file in os.listdir(source_folder):

    if file.lower().endswith(".jpg"):

        source_path = os.path.join(source_folder, file)

        destination_path = os.path.join(
            destination_folder, file
        )

        shutil.move(source_path, destination_path)

        print(file, "moved successfully!")

        print("All JPG files processed!")

    else:
        print("Source folder does not exist!")