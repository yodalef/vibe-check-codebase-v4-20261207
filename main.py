# Vibe Check - one line naming the vibe this codebase gives off.
# Revision: a truer, more specific vibe - apologies on both sides, tests skipped since 2022.
import os

TEXT = "My codebase gives off 'the comments apologize for the code, the code apologizes for the comments, and the tests have been skipped since 2022' energy."
LIMIT = 199


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
