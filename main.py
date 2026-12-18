import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    text = "As a prompt engineer, I argue with a digital toddler until it stops writing fanfiction and formats your crochet pattern."
    
    # Try production path first, fallback to local output for local testing
    output_paths = ["/output/entry.txt", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output", "entry.txt"), "output/entry.txt"]
    
    written = False
    for path in output_paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            written = True
            break
        except (PermissionError, OSError):
            continue
            
    if not written:
        # Fallback to current working directory output
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
