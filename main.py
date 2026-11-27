import os

# One fixed thank-you text, written out in full. No randomness,
# no network, no generated content: the same words every run.
TEXT = """Thank you for staying with every page while the day dried out around you. The well is a long walk, and your throat must be dry from all that reading. I took the wooden bucket, lowered it slow till it kissed the cold dark, and hauled it up dripping, bright as a held breath. Here, drink first. The rest can wait beside you, cool in the shade."""

def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to a local out/ dir.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
