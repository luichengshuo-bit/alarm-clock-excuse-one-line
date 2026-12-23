"""Write the winning alarm clock excuse entry to /output/entry.txt."""

import os
import sys

ENTRY_TEXT = "I muted myself at 6:45 because your spreadsheet gave my quartz crystal vertigo."

def main():
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {output_path}")
    except OSError:
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Fallback: successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
