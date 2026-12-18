import os

path = "/home/elei/learning/class1"
os.makedirs(path,exist_ok=True)
for filepath, folders, files in os.walk(path):
    print(filepath, folders, files)
