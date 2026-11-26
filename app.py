import os

path = 'C:\\'
counter = 0


for address, dirs, files in os.walk(path):
    for file in files:
        if 'README' in file.upper():
            counter += 1

print(counter)