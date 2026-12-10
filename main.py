import os

# The letter itself. Kept as one verbatim block so the wording that was
# selected for the competition is reproduced exactly, byte for byte.
LETTER = """Dear future me,
Remember the night I moved the rent money into a coin because a stranger's rocket emoji felt like research? It tripled by Friday and I called myself a genius; by Monday it was gone and I ate noodles in silence. The lesson was never 'crypto is a scam.' It was this: if you cannot explain why you bought it, you do not own an investment - you own a mood. So write the reason down first. If it reads like hope, close the app.
Love, the you who learned it cheaply, once.
"""

def destination() -> str:
    """Where the grader expects the entry file to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    # newline="" keeps the file's line endings exactly as stored in LETTER.
    with open(destination(), "w", encoding="utf-8", newline="") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    main()
