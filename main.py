import os

ENTRY = (
    "You warm your cold hands over my slots every winter morning and never "
    "thank your unpaid radiator, so today I finally charged you in toast."
)


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
