import hashlib
import os

def hash_file(path, algorithm="sha256"):
    """Reads a file in 4096-byte binary chunks and returns its hex digest."""
    try:
        hasher = hashlib.new(algorithm)
        with open(path, "rb") as f:
            while chunk := f.read(4096):
                hasher.update(chunk)
        return hasher.hexdigest()
    except FileNotFoundError:
        return "ERROR: File not found."
    except PermissionError:
        return "ERROR: Permission denied (cannot read file)."
    except OSError as e:
        return f"ERROR: Could not read file ({e})."

def hash_folder(folder_path, algorithm="sha256"):
    """Hashes all files in the specified folder."""
    if not os.path.isdir(folder_path):
        print(f"ERROR: Folder '{folder_path}' does not exist.")
        return

    print(f"\n--- Hashing '{folder_path}' using {algorithm.upper()} ---")
    for filename in sorted(os.listdir(folder_path)):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            file_hash = hash_file(file_path, algorithm)
            print(f"{filename:15} | {file_hash}")

if __name__ == "__main__":
    # Optional stretch goal: change 'sha256' to 'sha1' to compare
    choice = input("Choose algorithm (sha256 / sha1) [default: sha256]: ").strip().lower()
    if choice not in ("sha256", "sha1"):
        choice = "sha256"

    hash_folder("test_folder", choice)

    # Demonstrate error handling with a missing file
    print("\n--- Testing Error Handling ---")
    print("missing.txt     |", hash_file("test_folder/missing.txt", choice))