import os

ENTRY = 'Lock one face and room, hook with the result in second one, caption every spoken word, and end on the opening frame so the loop feels endless.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
