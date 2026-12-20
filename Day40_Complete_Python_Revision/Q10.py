# Q10. Shutil File Management

# Create a file backup program.

# Steps:

    # Import shutil and pathlib.
    # Create a test folder with sample files.
    # Copy a file to a backup folder.
    # Move another file to a different folder.
    # Handle missing files and invalid paths.

# -------------------------------------------------------------------------------------
import shutil
from pathlib import Path

# Step 1: Create folders
source = Path("test_folder")
backup = Path("backup_folder")
moved = Path("moved_folder")

source.mkdir(exist_ok=True)
backup.mkdir(exist_ok=True)
moved.mkdir(exist_ok=True)

# Step 2: Create sample files
(source / "file1.txt").write_text("Hello, this is file 1")
(source / "file2.txt").write_text("Hello, this is file 2")

# Step 3: Copy file to backup folder
try:
    file1 = source / "file1.txt"

    if file1.exists():
        shutil.copy2(file1, backup)
        print("File copied successfully!")
    else:
        print("File not found!")

except (OSError, shutil.Error) as e:
    print("Error:", e)

# Step 4: Move another file
try:
    file2 = source / "file2.txt"

    if file2.exists():
        shutil.move(str(file2), str(moved / file2.name))
        print("File moved successfully!")
    else:
        print("File not found!")

except (OSError, shutil.Error) as e:
    print("Error:", e)

print("File management completed!")