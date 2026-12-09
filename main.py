import os

ENTRY = (
    "In 30 ml alcohol I drop 6 bergamot, 4 orange, 3 mandarin, 2 orange blossom; "
    "3 Turkish rose, 2 jasmine, 2 ylang ylang, 1 mimosa; "
    "2 patchouli, 2 vanilla, 1 vetiver, 1 tonka, 1 opoponax, pinch of white musk. "
    "Shake, rest 28 days in the dark, strain, patch-test — it smells like her."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
