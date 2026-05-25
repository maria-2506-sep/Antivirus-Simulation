import os
import hashlib
import shutil
from datetime import datetime

folder_to_scan = "test_files"

scan_time = datetime.now()

safe_count = 0
infected_count = 0

def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()

def load_malware_hashes():

    with open("malware_hashes.txt", "r") as file:
        return file.read().splitlines()
    
def write_log(message):

    with open("scan_log.txt", "a") as log_file:
        log_file.write(message + "\n") 

malware_hashes = load_malware_hashes()

print("===================================")
print(" BASIC ANTIVIRUS SCANNER ")
print("===================================")

print(f"Scan Started: {scan_time}")
print("\nScanning files...\n")

for file_name in os.listdir(folder_to_scan):

    file_path = os.path.join(folder_to_scan, file_name)

    if os.path.isfile(file_path):

        file_hash = calculate_hash(file_path)

        try:
            file_hash = calculate_hash(file_path)

        except Exception as error:

            print(f"Error scanning {file_name}: {error}")
            continue

        print(f"Checking: {file_name}")
        print(f"Hash: {file_hash}")

        if file_hash in malware_hashes:
            infected_count += 1
            print("Malicious file detected!")
            quarantine_path = os.path.join("quarantine", file_name)
            shutil.move(file_path, quarantine_path)
            print(f"{file_name} moved to quarantine.\n")
            write_log(f"[INFECTED] {file_name} quarantined at {datetime.now()}")

        else:
            safe_count += 1
            print("File is safe.\n")
            write_log(f"[SAFE] {file_name} scanned at {datetime.now()}")

print("===== Scan Complete =====")
print(f"Safe files: {safe_count}")
print(f"Infected files: {infected_count}")
                

