"""冷萃浓缩配方：输出一条 ≤180 字符英文配方到 /output/entry.txt。"""
import os

ENTRY = "Mix 100g medium roast coffee at coarse salt grind with 400g cold filtered water in jar. Steep 16h. Strain. Never squeeze the grounds. Dilute 1 part concentrate with 2 parts milk."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    # 必备要素自检：克数/研磨/浸泡/稀释/防苦秘诀
    for token in ("100g", "400g", "coarse", "16h", "Never squeeze", "1 part", "2 parts"):
        assert token in ENTRY, token
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
