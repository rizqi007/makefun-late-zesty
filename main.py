import os

ENTRY = (
    "My fridge held my shoes hostage until I apologized for yesterday's "
    "leftover fish, and negotiations ran long."
)


def main():
    assert len(ENTRY) <= 160, "entry exceeds 160 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
