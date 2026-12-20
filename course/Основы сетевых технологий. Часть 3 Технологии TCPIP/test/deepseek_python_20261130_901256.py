import os

for i in range(1, 11):
    folder_name = f"test_{i}"
    os.makedirs(folder_name, exist_ok=True)
    print(f"Папка {folder_name} создана (или уже существовала).")