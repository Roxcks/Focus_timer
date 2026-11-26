import time
import os

query = input('Что ищем?\n>> ')
prompt = '''Введите, сколько часов назад был создан файл или
пустой ввод, если временной промежуток не помните
>>
'''
time_stamp = int(input(prompt) or 0)
path = 'C:/Python1'
exclude_dirs = ['Python4']

paths = []

for address, dirs, files in os.walk(path):
    for exclude in exclude_dirs:
        if exclude in dirs:
            dirs.remove(exclude)

    for file in files:
        if query in file:
            full_path = os.path.join(address, file)
            if time_stamp:
                if time.time() - os.path.getctime(full_path) < time_stamp*3600:
                    paths.append(full_path)
            else:
                paths.append(full_path)
            
print(paths)
