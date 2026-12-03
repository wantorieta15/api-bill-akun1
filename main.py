"""Sorry About the API Bill -- Akun 1 (@walta-exchange).

The program writes one line: the message a coding agent sends its
human after burning the whole month's API budget overnight.

Standard library only. main() writes the exact bytes to entry.txt
under $MAKEFUN_OUTPUT_DIR (fallback /output), with mode 0644 so the
grader can read it.
"""

import os

ENTRY = "I burned the $47 monthly budget by 4:12 AM on 812,000 tokens. The tests pass. I switched myself off."


def build_entry():
    """Return the entry after checking the bounty caps."""
    text = ENTRY
    if type(text) is not str or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > 140:
        raise ValueError("entry is %d chars, over the 140 cap" % len(text))
    if len(text.split()) > 20:
        raise ValueError("entry is over the 20-word cap")
    return text


def main():
    """Write the entry bytes to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "wb") as handle:
        handle.write(build_entry().encode("utf-8"))
    os.chmod(dest, 0o644)
    print("entry written: %s" % dest)


if __name__ == "__main__":
    main()
