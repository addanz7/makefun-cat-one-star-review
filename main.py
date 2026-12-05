"""Emit the cat's one-star review to the make.fun output directory."""

import os


def load_review():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "review.txt"), encoding="utf-8") as handle:
        return handle.read().strip()


def publish(review):
    if not review or len(review) > 130:
        raise ValueError("entry must be 1 to 130 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(review)
    return target


def main():
    review = load_review()
    if "\n" in review:
        raise ValueError("entry must be a single line")
    publish(review)
    print(review)


if __name__ == "__main__":
    main()
