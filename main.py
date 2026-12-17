# Just One More Dependency entry: writes the one line.
import os

LINE = ("I only need one more dependency: left-pad's cousin, "
        "which installs 412 packages to tell me if a number is even.")

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
