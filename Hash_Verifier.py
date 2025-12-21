import hashlib
import sys
from pathlib import Path

CHUNK_SIZE = 4096                                                                               # Read file in 4KB chunks


def calculate_hash(file_path: Path, algorithm: str) -> str:        #---------------------------- Calculate the hash of a file using the selected algorithm.
    
    hasher = hashlib.new(algorithm)

    with file_path.open("rb") as file:                             # ---------------------------- Open file in binary mode
        for chunk in iter(lambda: file.read(CHUNK_SIZE), b""):     # ---------------------------- Read file in chunks     
            hasher.update(chunk)

    return hasher.hexdigest()                                       # ---------------------------- Return the hexadecimal digest of the hash


def get_algorithm() -> str:             
    """Prompt user to select a hashing algorithm."""
    print("\nSelect a hash algorithm:")
    print("1. MD5")
    print("2. SHA-256")
    print("3. SHA-512")

    choice = input("Enter choice (1/2/3): ").strip()            # ---------------------------- Get user choice

    if choice == "1":
        return "md5"
    elif choice == "2":
        return "sha256"
    elif choice == "3":
        return "sha512"
    else:
        print("Invalid selection.")
        sys.exit(1)


def main():                                                      #------------------------------- Main function to run the hash verification tool
    print("=== File Integrity Verification Tool ===")

    file_input = input("Enter the full path to the file without quotation: ").strip()   # ---------- Get file path from user
    file_path = Path(file_input)

    if not file_path.is_file():
        print("Error: File not found or invalid path.")
        sys.exit(1)

    algorithm = get_algorithm()                                         # ---------------------------- Get hashing algorithm from user
    expected_hash = input("Enter the expected hash value if available if not press enter: ").strip().lower()
    if not expected_hash:
        print("No expected hash provided.")
        expected_hash = "N/A"     

    print("\nCalculating hash, please wait...")
    actual_hash = calculate_hash(file_path, algorithm)                  # ---------------------------- Calculate the actual hash of the file

    print(f"\nAlgorithm Used: {algorithm.upper()}")
    print(f"Expected Hash: {expected_hash}")
    print(f"Actual Hash:   {actual_hash}")

    if actual_hash == expected_hash:
        print("\n[OK] File integrity verified. No unauthorized changes detected.")
    else:
        print("Warning: The file may have been altered or corrupted if no expected hash was provided.")
        exit_program = input("Press any key to exit: ").strip().lower()
        if exit_program == ' ':
            sys.exit(1)
           
        

if __name__ == "__main__":
    main()