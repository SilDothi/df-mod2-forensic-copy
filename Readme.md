Below is a paste-ready `README.md` draft you can copy into your repo and then replace the hash placeholder sections with your actual CSV output values.

````markdown
# Darek Mason  
## P2 Make Forensic Copies

## Project Overview
This project demonstrates how to create a forensic copy of a group of files using PowerShell and then verify the integrity of the copied files by comparing SHA256 hash values.

The repository contains:
- 5 example evidence files
- 1 PowerShell script that automates the forensic copy workflow
- generated hash report output files

This assignment was created for the **P2 Make Forensic Copies** class activity.

---

## Purpose
The purpose of this project is to demonstrate a basic digital forensics workflow:

1. Calculate SHA256 hashes for the original evidence files
2. Create a copy of the evidence files
3. Calculate SHA256 hashes for the copied files
4. Compare the original and copied hash values
5. Confirm whether the copied files are identical to the originals

This process helps verify file integrity and supports forensic validation.

---

## Evidence Files Included
The repository includes 5 example files of different file types:

- 2 `.docx` files
- 1 `.png` file
- 1 `.jpg` file
- 1 `.py` file

These files are stored in the `evidence` folder and are used as the source files for hashing and copying.

---

## Script Included
The repository includes a PowerShell script:

- `001-fc-script.ps1`

This script performs the full workflow for the assignment.

---

## What the Script Does
The PowerShell script performs the following actions:

### 1. Hash the Original Evidence Files
The script uses PowerShell to calculate the SHA256 hash for all files in the `evidence` folder and exports the results to a CSV file named:

- `Evidence-Original-Hashes.csv`

### 2. Create a Forensic Copy Folder
The script creates a new folder named:

- `evidence-COPY`

It then copies all files from the original `evidence` folder into `evidence-COPY`.

### 3. Hash the Copied Files
The script calculates SHA256 hashes for all files in the `evidence-COPY` folder and exports the results to a CSV file named:

- `Evidence-Copy-Hashes.csv`

### 4. Compare Original and Copied Hashes
The script imports both CSV files and compares:
- the file name
- the SHA256 hash value

The script compares file **content integrity** using the filename and hash value rather than the full original path, since the copied files exist in a different folder path.

### 5. Output PASS or FAIL to the Terminal
After comparing the original and copied file hashes, the script prints one of the following messages in the PowerShell terminal:

- `PASS: Hashes match. The copied files are identical to the originals.`
- `FAIL: Hashes do NOT match. Differences were found.`

If differences exist, the script also displays the differences in the terminal.

---

## Repository Structure
```text
df-mod2-forensic-copy/
├── evidence/
│   ├── [2 .docx files]
│   ├── [1 .png file]
│   ├── [1 .jpg file]
│   └── [1 .py file]
├── evidence-COPY/
├── evidence-hashes/
│   ├── Evidence-Original-Hashes.csv
│   └── Evidence-Copy-Hashes.csv
└── 001-fc-script.ps1
````

---

## Requirements

To run this project locally, you need:

* Windows
* PowerShell
* permission to read from and write to the project folders

---

## Important Notes

This script is currently written with **hard-coded Windows file paths**. Before running it on another machine or in another location, the folder paths should be updated to match your local environment.

Current script paths expect the project to be located at:

```text
C:\Projects\df-mod2-forensic-copy\
```

If your local project is stored somewhere else, update the paths in the script before running it.

Examples of paths that may need to be changed:

* source evidence folder
* copy destination folder
* hash output folder
* CSV comparison paths

---

## How to Run the Script

Open PowerShell and navigate to the project folder:

```powershell
cd "C:\Projects\df-mod2-forensic-copy"
```

Run the script:

```powershell
.\001-fc-script.ps1
```

If PowerShell blocks script execution, you may need to temporarily allow script execution in the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then run the script again:

```powershell
.\001-fc-script.ps1
```

---

## Expected Output

When the script runs successfully, it should:

1.  create a .CSV hash report in the evidence-hashes' folder for the original files
2. create the `evidence-COPY` folder
3. copy all original files into that folder
3. create the CSV hash report in the `evidence-hashes` folder for the copied files
4. print a PASS or FAIL result in the PowerShell terminal

Expected successful terminal output:


PASS: Hashes match. The copied files are identical to the originals.

## Hash Report Output

Below are the generated hash report sections for this assignment.

### Evidence-Original-Hashes.csv

"Algorithm","Hash","Path"
"SHA256","AA09FAB0B52FD9227452A5AE83CCDA8FD48EA2B70E06DC952E83D051CBDA4106","C:\Projects\df-mod2-forensic-copy\evidence\HR Job Advert.docx"
"SHA256","79A94F6D5EBF03D9859E66E9B3AFF130E209B560E9214E435301802150448F86","C:\Projects\df-mod2-forensic-copy\evidence\MasonMod2ProjectAlgorithm.docx"
"SHA256","6C1A7282B23134528CCF91D59B194AD0FE45C7C12A0AD3313BCFDF5EDF6719E8","C:\Projects\df-mod2-forensic-copy\evidence\Quality PSA.png"
"SHA256","075408E87B8CD1C8C71A784D4CE8B2BD7BE9D266862FC9BD5275FD688FE13602","C:\Projects\df-mod2-forensic-copy\evidence\Rosnet Logo.jpg"
"SHA256","F785FDA0B584F1AA7B541616CC4015642EB1D8654228764463D65FF2DC43C229","C:\Projects\df-mod2-forensic-copy\evidence\turtleModuleExample.py"

### Evidence-Copy-Hashes.csv

"Algorithm","Hash","Path"
"SHA256","AA09FAB0B52FD9227452A5AE83CCDA8FD48EA2B70E06DC952E83D051CBDA4106","C:\Projects\df-mod2-forensic-copy\evidence-COPY\HR Job Advert.docx"
"SHA256","79A94F6D5EBF03D9859E66E9B3AFF130E209B560E9214E435301802150448F86","C:\Projects\df-mod2-forensic-copy\evidence-COPY\MasonMod2ProjectAlgorithm.docx"
"SHA256","6C1A7282B23134528CCF91D59B194AD0FE45C7C12A0AD3313BCFDF5EDF6719E8","C:\Projects\df-mod2-forensic-copy\evidence-COPY\Quality PSA.png"
"SHA256","075408E87B8CD1C8C71A784D4CE8B2BD7BE9D266862FC9BD5275FD688FE13602","C:\Projects\df-mod2-forensic-copy\evidence-COPY\Rosnet Logo.jpg"
"SHA256","F785FDA0B584F1AA7B541616CC4015642EB1D8654228764463D65FF2DC43C229","C:\Projects\df-mod2-forensic-copy\evidence-COPY\turtleModuleExample.py"

## Verification Result

The copied files were verified by comparing the SHA256 hash values of the original files and the copied files.

**Result:**

PASS: Hashes match. The copied files are identical to the originals.


## Forensic Relevance

In digital forensics, hashing is used to verify that a file has not changed. A forensic copy should produce the same hash value as the original file if the copy is exact.

This project demonstrates that:

* original evidence files can be hashed before copying
* copied files can be hashed after copying
* the original and copied files can be validated as identical using SHA256

This supports the concept of forensic integrity and validation.

---

## Limitations

This project is a basic classroom demonstration and has several limitations:

* the script uses hard-coded paths
* it is intended for local Windows PowerShell use
* it does not include advanced logging or error handling
* it assumes the folder structure already exists or can be created locally

Even with those limitations, it demonstrates the core forensic process of hashing, copying, and validating evidence files.

---

## Author

**Darek Mason**
