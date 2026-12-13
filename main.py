import os

MIRROR_NOTE = (
    "I left your glasses by the blue mug so you can read this: "
    "breakfast is ready, and the plant you keep apologising to is thriving."
)


def note_line():
    return MIRROR_NOTE


def main():
    line = note_line()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
