import os

ENTRY = "Use 150g coarse coffee and 600g cold water. Steep 16 hours in fridge. Strain twice. Mix 1 part concentrate with 1 part water. Secret: add a tiny pinch of salt to kill bite."


def main():
    assert 1 <= len(ENTRY) <= 180
    for token in ("150g", "600g", "coarse", "16 hours", "1 part concentrate with 1 part water", "salt"):
        assert token in ENTRY, token
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
