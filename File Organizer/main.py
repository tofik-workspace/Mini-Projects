import os 
import shutil

# folder path to organize
FOLDER_PATH = os.getcwd()  # Current working directory 

#file type mappings
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Videos': ['.mp4', '.avi', '.mov'],
    'Archives': ['.zip', '.rar', '.tar.gz'],
    'Scripts': ['.js', '.sh']
}

# create folder if they don't exist
for folder in FILE_TYPES.keys(): # create folders for each file type
    folder_path = os.path.join(FOLDER_PATH, folder) # create the folder path
    if not os.path.exists(folder_path): # check if the folder already exists
        os.makedirs(folder_path) # create the folder if it doesn't exist



# organize files 

for file in os.listdir(FOLDER_PATH): # iterate through files in the folder
    file_path = os.path.join(FOLDER_PATH, file) # get the full path of the file

    # skip directories
    if os.path.isdir(file_path):
        continue
    # print(os.path.splitext(file))
    # get the file extension
    file_ext = os.path.splitext(file)[1].lower()  # split the file name and extension

    for folder, extensions in FILE_TYPES.items(): # iterate through the file types
        if file_ext in extensions: # check if the file extension matches the file type
            shutil.move(file_path, os.path.join(FOLDER_PATH, folder, file)) # move the file to the corresponding folder
            

print("Files organized successfully ✅")
