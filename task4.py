import os

def rename_files_in_folder(folder_path):
    try:
        files = os.listdir(folder_path)  # List all files in folder
        count = 1

        for filename in files:
            old_path = os.path.join(folder_path, filename)

            # Skip if it's a folder
            if os.path.isdir(old_path):
                continue

            # Extract file extension
            extension = os.path.splitext(filename)[1]

            # New file name
            new_name = f"file_{count}{extension}"
            new_path = os.path.join(folder_path, new_name)

            # Rename file
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_name}")
            count += 1

        print("\nRenaming completed!")

    except Exception as e:
        print(f"Error: {e}")


# Example usage
folder = input("Enter folder path: ")
rename_files_in_folder(folder)
