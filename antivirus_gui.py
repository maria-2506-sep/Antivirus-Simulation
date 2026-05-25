import tkinter as tk
import os
import hashlib
import shutil
import time
from datetime import datetime
from tkinter import filedialog
from tkinter import simpledialog

# -----------------------------
# FOLDER PATHS
# -----------------------------

QUARANTINE_PASSWORD = "admin123"
folder_to_scan = ""
quarantine_folder = "quarantine"

# -----------------------------
# LOAD MALWARE HASHES
# -----------------------------

def load_malware_hashes():

    with open("malware_hashes.txt", "r") as file:
        return file.read().splitlines()

# -----------------------------
# CALCULATE FILE HASH
# -----------------------------

def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()

def browse_folder():

    global folder_to_scan

    selected_folder = filedialog.askdirectory()

    if selected_folder:

        folder_to_scan = selected_folder

        folder_label.config(
            text=f"Selected Folder:\n{folder_to_scan}"
        )

# -----------------------------
# START SCAN FUNCTION
# -----------------------------

def start_scan():

    output_box.delete(1.0, tk.END)

    status_label.config(
        text="Status: Scanning...",
        fg="yellow"
    )

    window.update()

    if folder_to_scan == "":

        output_box.insert(
            tk.END,
            "Please select a folder first.\n"
        )

        return

    malware_hashes = load_malware_hashes()

    safe_count = 0
    infected_count = 0

    scan_time = datetime.now()

    output_box.insert(tk.END, "====================================\n")
    output_box.insert(tk.END, " BASIC ANTIVIRUS SCANNER\n")
    output_box.insert(tk.END, "====================================\n\n")

    output_box.insert(tk.END, f"Scan Started: {scan_time}\n\n")

    for file_name in os.listdir(folder_to_scan):

        file_path = os.path.join(folder_to_scan, file_name)

        if os.path.isfile(file_path):

            output_box.insert(tk.END, f"Checking: {file_name}\n")

            window.update()

            time.sleep(0.5)
            
            try:

                file_hash = calculate_hash(file_path)

                if file_hash in malware_hashes:

                    infected_count += 1

                    output_box.insert(
                        tk.END,
                        "Malicious file detected!\n"
                    )

                    quarantine_path = os.path.join(
                        quarantine_folder,
                        file_name
                    )

                    shutil.move(file_path, quarantine_path)

                    output_box.insert(
                        tk.END,
                        f"{file_name} moved to quarantine.\n\n"
                    )

                else:

                    safe_count += 1

                    output_box.insert(
                        tk.END,
                        "File is safe.\n\n"
                    )

            except Exception as error:

                output_box.insert(
                    tk.END,
                    f"Error scanning {file_name}: {error}\n\n"
                )

    output_box.insert(tk.END, "====================================\n")
    output_box.insert(tk.END, " SCAN COMPLETE\n")
    output_box.insert(tk.END, "====================================\n\n")

    output_box.insert(tk.END, f"Safe Files: {safe_count}\n")
    output_box.insert(tk.END, f"Infected Files: {infected_count}\n")

    status_label.config(
        text="Status: Scan Complete",
        fg="lime"
    )

# -----------------------------
# GUI WINDOW
# -----------------------------

window = tk.Tk()

window.title("Basic Antivirus Scanner")

window.geometry("700x500")

window.configure(bg="#1e1e1e")

# -----------------------------
# HEADING
# -----------------------------

heading = tk.Label(
    window,
    text="Basic Antivirus Scanner",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="lime"
)

heading.pack(pady=20)

browse_button = tk.Button(
    window,
    text="Browse Folder",
    font=("Arial", 12),
    bg="blue",
    fg="white",
    padx=15,
    pady=8,
    command=browse_folder
)

browse_button.pack(pady=5)

folder_label = tk.Label(
    window,
    text="No folder selected",
    font=("Arial", 10),
    bg="#1e1e1e",
    fg="white"
)

folder_label.pack(pady=5)

# -----------------------------
# SCAN BUTTON
# -----------------------------

scan_button = tk.Button(
    window,
    text="Start Scan",
    font=("Arial", 14),
    bg="green",
    fg="white",
    padx=20,
    pady=10,
    command=start_scan
)

scan_button.pack(pady=10)

# -----------------------------
# OUTPUT BOX
# -----------------------------

frame = tk.Frame(window)

frame.pack(pady=20)

scrollbar = tk.Scrollbar(frame)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

output_box = tk.Text(
    frame,
    height=18,
    width=75,
    font=("Consolas", 10),
    bg="black",
    fg="lime",
    insertbackground="white",
    yscrollcommand=scrollbar.set
)

output_box.pack(side=tk.LEFT)

scrollbar.config(command=output_box.yview)

# -----------------------------
# RUN WINDOW
# -----------------------------

def clear_results():

    output_box.delete(1.0, tk.END)

clear_button = tk.Button(
    window,
    text="Clear Results",
    font=("Arial", 12),
    bg="orange",
    fg="white",
    padx=15,
    pady=8,
    command=clear_results
)

clear_button.pack(pady=5)

exit_button = tk.Button(
    window,
    text="Exit",
    font=("Arial", 12),
    bg="red",
    fg="white",
    padx=15,
    pady=8,
    command=window.destroy
)

exit_button.pack(pady=5)

status_label = tk.Label(
    window,
    text="Status: Idle",
    font=("Arial", 11, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

status_label.pack(pady=5)

def open_quarantine():

    password = simpledialog.askstring(
        "Password",
        "Enter quarantine password:",
        show="*"
    )

    if password == QUARANTINE_PASSWORD:

        quarantine_path = os.path.abspath("quarantine")

        os.startfile(quarantine_path)

    else:

        output_box.insert(
            tk.END,
            "\nIncorrect password!\n"
        )

quarantine_button = tk.Button(
    window,
    text="Open Quarantine",
    font=("Arial", 12),
    bg="purple",
    fg="white",
    padx=15,
    pady=8,
    command=open_quarantine
)

quarantine_button.pack(pady=5)

window.mainloop()