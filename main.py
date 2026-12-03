import os
import shutil

#folder path you want to organize
folder_path = os.getcwd()  # Current working directory
#file type mapping
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".avif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".flac"]
}



#create folder if they don't exist
for folder in file_types.keys():
    folder_dir = os.path.join(folder_path, folder)
    if not os.path.exists(folder_dir):
        os.makedirs(folder_dir)

#organize files
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)
    #skip folders
    if os.path.isdir(file_path):
        continue   

    #get file extension
    file_ext = os.path.splitext(file)[1].lower()

    for folder, extensions in file_types.items():
        if file_ext in extensions:
            shutil.move(file_path, os.path.join(folder_path, folder, file))
        
print("Files organized successfully!")



