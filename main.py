"""Write one human-proof sentence to entry.txt."""

# The toaster always wins; that is the point.

import os

JOKE = "I once argued with my toaster for twenty minutes about whether the bread was done, and the toaster won."

def main():
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)

if __name__ == "__main__":
    main()
