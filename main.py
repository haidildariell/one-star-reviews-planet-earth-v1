import os

def build_review():
    opener = "One star. Rented a planet with a beach, "
    sand = "got sand in my sandwich, "
    crabs = "crabs stealing my fries, "
    tide = "and the tide casually eating my only towel."
    return opener + sand + crabs + tide


def validate(text):
    if not 1 <= len(text) <= 159:
        raise ValueError("review length out of range: %d" % len(text))
    return text


def main():
    review = validate(build_review())
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(review)


if __name__ == "__main__":
    main()
