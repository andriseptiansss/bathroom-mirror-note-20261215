import os

NOTE = (
    "Morning love, coffee's by the sink, keys are by the toaster, "
    "and no, don't text your ex before 9am."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(NOTE)
    except OSError:
        pass
    print(NOTE)


if __name__ == "__main__":
    main()
