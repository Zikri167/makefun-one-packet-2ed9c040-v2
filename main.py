import os

SENTENCE = (
    "Toss hot noodles dan-dan style in chili crisp, ground peanuts "
    "and black vinegar until glossy, then top with a jammy egg whose "
    "molten yolk coats each tingling strand."
)


def main():
    if os.path.isdir("/output"):
        path = os.path.join("/output", "entry.txt")
    else:
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
