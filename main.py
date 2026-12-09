import os

# The cat on the keys is a hostage situation.
# Eye contact makes it deliberate, not accidental.
# "Head of security" is the promotion punchline.
# Believable to anyone who has lived with a cat.
# One sentence, well under 140 characters.
# The excuse admits defeat gracefully.
# No traffic, no alarm clock cliches.
# The laugh comes from the cat's authority.
# Revised: checked length against the 140 cap.
LINE = (
    "My cat sat on my keys, looked me in the eye, and promoted "
    "herself to head of security."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
