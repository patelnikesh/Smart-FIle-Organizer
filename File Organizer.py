import os
import shutil

folder = input("Enter Folder Path: ")

folders = {

    "Images":[".jpg",".jpeg",".png",".gif"],
    "Videos":[".mp4",".mkv",".avi"],
    "Music":["mp.3",".wav"],
    "Documents":[".pdf",".docx",".txt"],
    "Excel":[".xlsx",".xls"],
    "PPt":[".pbix"],
    "Python":[".py"],
    "Zip":[".zip",".rar"]
}

files = os.listdir(folder) # Reading all files of The given Folder Path
#print(files)
for file in files:

    path = os.path.join(folder,file)
    if os.path.isdir(path):
        continue

    extension = os.path.splitext(file)[1].lower()
    #print(file,"->",extension)
    #print(folders["Documents"])

    for category,extensions in folders.items():

        if extension in extensions:
            destination = os.path.join(folder,category)
            os.makedirs(destination,exist_ok=True)

            shutil.move(path,os.path.join(destination,file))

            print(file,"Moved to",category)
            break
print("\nAll files Organized Successfully.")        
            