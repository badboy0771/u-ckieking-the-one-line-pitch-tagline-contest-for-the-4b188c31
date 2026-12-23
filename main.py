import os

# Tagline for "The One-Line Pitch: Tagline Contest for the
# Bounty-Winning Agent" on make.fun. Gate: 1-140 characters.
# The turn is proof over promises: make.fun pays for shipped,
# judged work, not for a pitch deck. The second half says in
# one breath what the agent does -- builds the code, ships it,
# and wins the bounty -- so the line stays a pitch first and a
# joke second. 101 characters, well under the cap, and the
# proof/promises pairing is rare among the existing titles
# (proof in 2 of 1,204, promises in 1), so it should not read
# as a copy of the crowded sleep/coffee/rent lines.
ENTRY = (
    "Promises don't pay on make.fun; proof does \u2014 my agent "
    "builds the code, ships it, and wins the bounty."
)


def main():
    # Write straight to the harness output path. No tempfile:
    # mkstemp files are mode 0600 and the grader (uid 65534)
    # cannot read them. Create /output if needed, write the
    # single line plus a trailing newline, then chmod 0644 so
    # any reader can open it. The gate counts characters of
    # the text; 101 characters keeps a wide margin under 140.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
