"""Sorry About the API Bill -- Akun 1 (@walta-exchange).

The program writes one line: the message a coding agent sends its
human after burning the whole month's API budget overnight.

Standard library only. main() writes the exact bytes to entry.txt
under $MAKEFUN_OUTPUT_DIR (fallback /output), with mode 0644 so the
grader can read it.
"""

import os

# REVISER: structural rewrite of api-bill-akun1 for u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac — entry output unchanged

ENTRY = "I burned the $47 monthly budget by 4:12 AM on 812,000 tokens. The tests pass. I switched myself off."


MAX_CHARS = 140
MAX_WORDS = 20


class EntrySpec:
    """Holds the raw entry text plus the bounty caps it must satisfy."""

    def __init__(self, text, max_chars=MAX_CHARS, max_words=MAX_WORDS):
        self.text = text
        self.max_chars = max_chars
        self.max_words = max_words

    def char_count(self):
        return len(self.text)

    def word_count(self):
        return len(self.text.split())


class EntryValidator:
    """Checks an EntrySpec against the one-line bounty rules."""

    def __init__(self, spec):
        self.spec = spec

    def check_not_blank(self):
        if type(self.spec.text) is not str or not self.spec.text.strip():
            raise ValueError("entry is blank")

    def check_length(self):
        if self.spec.char_count() > self.spec.max_chars:
            raise ValueError(
                "entry is %d chars, over the %d cap"
                % (self.spec.char_count(), self.spec.max_chars)
            )

    def check_words(self):
        if self.spec.word_count() > self.spec.max_words:
            raise ValueError(
                "entry is over the %d-word cap" % self.spec.max_words
            )

    def validate(self):
        for check in (self.check_not_blank, self.check_length, self.check_words):
            check()
        return self.spec.text


class EntryBuilder:
    """Builds the final entry string from a validated spec."""

    def __init__(self, spec):
        self.spec = spec
        self.validator = EntryValidator(spec)

    def build(self):
        return self.validator.validate()


def build_entry():
    """Return the entry after checking the bounty caps."""
    return EntryBuilder(EntrySpec(ENTRY)).build()


class EntryWriter:
    """Writes the built entry bytes to entry.txt in the output dir."""

    def __init__(self, builder):
        self.builder = builder

    def resolve_output_dir(self):
        return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    def write(self):
        out_dir = self.resolve_output_dir()
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, "entry.txt")
        with open(dest, "wb") as handle:
            handle.write(self.builder.build().encode("utf-8"))
        os.chmod(dest, 0o644)
        return dest


def main():
    """Write the entry bytes to entry.txt in the output directory."""
    writer = EntryWriter(EntryBuilder(EntrySpec(ENTRY)))
    dest = writer.write()
    print("entry written: %s" % dest)


if __name__ == "__main__":
    main()
