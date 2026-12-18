"""Kitchen Perfumery entry program.

Writes one beginner-friendly, Black Opium-inspired perfume recipe
(at most 1000 characters) as entry.txt inside MAKEFUN_OUTPUT_DIR,
falling back to /output when that variable is not set. The output
never lands inside this repository, so a read-only grader checkout
is fine.
"""

import os

ENTRY_PARTS = [
    "Black Opium-inspired perfume, 30 g batch at about 20% strength. ",
    "Weigh on a 0.1 g scale: perfumer's alcohol (190-proof ethanol) 24.0 g, ",
    "coffee CO2 extract 1.0 g, vanilla absolute 1.5 g, jasmine absolute 0.8 g, ",
    "orange blossom absolute 0.6 g, pear fragrance oil 0.5 g, ",
    "pink pepper essential oil 0.2 g, patchouli essential oil 0.6 g, ",
    "cedarwood essential oil 0.8 g (6.0 g scent in total). ",
    "Pour the alcohol into a clean dark glass bottle. ",
    "Add the base first - patchouli, cedar, vanilla, coffee - ",
    "and swirl until dissolved. ",
    "Add jasmine and orange blossom, then pear and pink pepper last ",
    "so the bright top notes stay fresh. ",
    "Cap tightly, shake gently, and macerate in a cool dark cupboard ",
    "for 3 weeks, shaking once a day in the first week, ",
    "then cure undisturbed 2 days before wearing. ",
    "Patch test first: dab one drop on the inner elbow, wait 24 hours, ",
    "and do not use it if skin itches or reddens. ",
    "Keep away from flame, eyes and broken skin; label the bottle with the date.",
]

def build_entry_text():
    """Join the recipe fragments into the single entry text."""
    return "".join(ENTRY_PARTS)


def resolve_output_dir():
    """Return the grader output directory, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(output_dir):
    """Create the output directory and write entry.txt inside it."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_entry_text() + "\n")
    return output_path


def main():
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
