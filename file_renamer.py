import os
import shutil

source_folder = input("Enter source folder path: ").strip()
base_name = input("Enter base name (e.g. photo): ").strip()

print("\nChoose an option:")
print("1 - Rename in same folder")
print("2 - Copy & rename to new folder")

choice = input("Enter 1 or 2: ").strip()

files = [f for f in os.listdir(source_folder)
         if os.path.isfile(os.path.join(source_folder, f))]

if not files:
    print("No files found.")
    exit()

print("\n--- PREVIEW ---")
preview_list = []

for index, filename in enumerate(files, start=1):
    extension = os.path.splitext(filename)[1]
    new_name = f"{base_name}_{index:03d}{extension}"
    preview_list.append((filename, new_name))
    print(f"{filename}  ->  {new_name}")

confirm = input("\nProceed with these changes? (y/n): ").strip().lower()

if confirm != "y":
    print("Operation cancelled.")
    exit()

if choice == "2":
    target_folder = os.path.join(source_folder, "renamed_files")
    os.makedirs(target_folder, exist_ok=True)

for old_name, new_name in preview_list:
    old_path = os.path.join(source_folder, old_name)

    if choice == "1":
        new_path = os.path.join(source_folder, new_name)
        os.rename(old_path, new_path)
    elif choice == "2":
        new_path = os.path.join(target_folder, new_name)
        shutil.copy(old_path, new_path)
    else:
        print("Invalid choice.")
        break

print("Done successfully.")
