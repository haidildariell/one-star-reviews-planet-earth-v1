"""One-Star Reviews of Planet Earth — entry writer.

Writes a single one-star review line for Planet Earth to
/output/entry.txt, with no trailing newline. Deterministic,
no network access, no dynamic code execution.
"""

import os

REVIEW = (
    "One star. Rented a planet with a beach, got sand in my sandwich, "
    "crabs stealing my fries, and the tide casually eating my only towel."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
