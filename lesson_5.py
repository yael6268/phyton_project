import os

def createFolder(path):
    os.makedirs(path, exist_ok=True)

def deleteFolder(path):
    os.rmdir(path)
def createFile(path):
   filepath= os.path.join(path, "new_file.txt")
   f= open(filepath, "a")
def adddata(path):
   filename="new_file.txt"
   data="hello world"
   x = os.path.join(path, filename)
   with open(x, "w") as f:
      f.write(data)
def deletefile(path):
    filepath = os.path.join(path, "new_file.txt")
    os.remove(filepath)

def list_files_scandir(path='.'):
    with os.scandir(path) as entries:
        for entry in entries:
            if entry.is_file():
                print(entry.path)
            elif entry.is_dir():
                list_files_scandir(entry.path)
def nitov(path):
    for entry in os.scandir(path):
        if entry.is_file():
           print((f"File: {entry.name}, Path: {entry.path}"))
# Specify the directory path you want to start from
directory_path = './'

path=r"C:\יעל\שנה ב\פייתון\lesson_5"
createFolder(path)
#deleteFolder(path)

createFile(path)
adddata(path)
deletefile(path)
list_files_scandir(directory_path)
nitov(directory_path)