import os

ENTRY = (
    "100g coarse coffee (sea-salt size) + 800g cold water (1:8) in jar. "
    "Stir 30s, cover, fridge 16h. Secret: sift out fines and never squeeze "
    "grounds. Paper-filter; dilute 1:1 water."
)


def main():
    # 1:8 concentrate diluted 1:1 lands at a balanced 1:16 in the cup;
    # sifting fines and never squeezing grounds keep bitterness out.
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
