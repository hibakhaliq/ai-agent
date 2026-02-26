from pathlib import Path

NEEDS = Path("C:/AI_Employee_Vault/Needs_Action")

for file in NEEDS.iterdir():
    if file.is_file():
        print(f"Processing {file.name}...")
        # do something with file here